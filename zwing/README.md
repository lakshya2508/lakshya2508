# Zwing · One booking, one driver

I'm building a ride-booking pilot for Wani, Maharashtra. A rider can lose connectivity just after tapping **Book**. Meanwhile, two drivers can see the same offer. The system needs to recognize a retry and settle competing claims even when the phones disagree.

[Watch the simulated trip](https://www.linkedin.com/feed/update/urn:li:activity:7539609403608563712/) · [Inspect the standalone Python example](dispatch_demo.py)

## What happens when responses arrive late?

```mermaid
sequenceDiagram
    participant R as Rider
    participant S as Booking API
    participant A as Driver A
    participant B as Driver B
    R->>S: Book with request key K
    S--xR: Confirmation lost
    R->>S: Retry with K
    S-->>R: Existing ride
    A->>S: Accept
    B->>S: Accept
    S-->>A: Assigned
    S-->>B: 409 · Offer unavailable
```

In this example A reaches the critical section first. Either driver could win.

The Python pilot looks up the **rider and request key together**. A second rider can use the same key independently. The app must reuse its key after a timeout. A fresh key would identify a new request.

The PostgreSQL pilot serializes dispatch updates with a transaction-level advisory lock. Before assigning a ride, the API checks that the offer is open, the driver is eligible and the driver has no active trip. A repeat acceptance from the assigned driver succeeds harmlessly.

The shared lock also makes unrelated rides wait. Before changing it, I'd measure lock wait time and 95th-percentile acceptance latency under concurrent load. Locking only the ride would leave another race to solve — one driver accepting two different rides.

## Run a smaller experiment

From the root of this repository, run with Python 3.9 or later.

```sh
python3 zwing/dispatch_demo.py
```

Each round repeats a booking, reuses its key for a different rider and releases two driver threads together. Each thread opens its own SQLite connection. A conditional update can claim only an unassigned row. The test checks that exactly one driver reports success and the saved driver matches the winner.

**Local result** — 100 of 100 rounds passed. This independent model tests the rules using SQLite. PostgreSQL contention, GPS eligibility and phone reconnects remain outside the experiment.

## How much would a driver keep?

The separate hosted 0.16 fare preview lets me compare proposed payouts while keeping the pilot's checkout tariff unchanged. I ran its offline checks with a synthetic 5 km, 15 minute trip on day 91, with no waiting charges.

| Service | Proposed gross | Difference | Projected driver net |
| --- | ---: | ---: | ---: |
| Bike | ₹57.50 | ₹5.75 | ₹51.75 |
| Auto | ₹100.00 | ₹10.00 | ₹90.00 |
| Parcel | ₹67.50 | ₹10.12 | ₹57.38 |

Pickup distance matters separately. A driver travelling over 4 km to collect a rider must explicitly confirm the offer. The preview freezes pickup distance at acceptance so later GPS updates cannot change that estimate. These figures exclude real vehicle costs and do not establish actual earnings.

## How long does the fare calculation take?

The Zwing 0.16 preview took **10.18 ms at the median and 11.50 ms at p95 per batch of 10,000 calculations** in one local run. The fare checks passed before timing.

I loaded the private hosted handler in a Node.js 24.24.0 VM with server startup stubbed out. Each batch cycled through bike, auto and parcel using the same 5 km, 900 second, day 91 fixture and accumulated the resulting net payouts. I discarded one warm-up batch, timed 30 sequential batches with `performance.now()` and used the middle pair and 29th sorted sample.

These timings isolate calculations on a fixed input. They exclude HTTP, routing, database access and contention. Hardware and runtime load can change the result. The next useful benchmark would measure simultaneous accept requests against a staging database.

## Next field test

Interrupt the rider's connection after the server commits a booking. Reconnect and retry while two eligible drivers accept. Compare the ride ID on both sides, confirm that only one driver can start the trip and verify that the rider sees a single history entry.
