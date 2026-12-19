# Lakshya Rupesh Kucheriya

**Software engineering · Android · Python · PostgreSQL**  
B.E. Information Technology, Sipna College of Engineering & Technology · Graduating June 2027

I build Android apps and Python backends. My main project is **Zwing**, a ride-booking pilot for my hometown of Wani, Maharashtra. I’m looking for software engineering internships and graduate roles.

**[Portfolio & résumé](https://lakshya-kucheriya.lakshkucheriya2005.chatgpt.site)** · **[Read the Zwing case study](https://github.com/lakshya2508/lakshya2508/tree/main/zwing)** · [Watch the 60-second Zwing demo](https://www.linkedin.com/feed/update/urn:li:activity:7539609403608563712/) · [Message me on LinkedIn](https://www.linkedin.com/in/lakshya-kucheriya-55276025a/)

The demo shows the rider and driver interfaces with simulated trip data. The pilot source is private.

## Applied machine learning · Handwritten digits

**[What does a one-pixel shift cost a classifier?](https://github.com/lakshya2508/lakshya2508/tree/main/digit-shift)** Training with translations improved shifted-image accuracy from **41.32% to 74.58%**, but clean accuracy fell from **95.56% to 88.89%**. The study includes a baseline, per-digit errors and a paired bootstrap confidence interval.

## Code you can run

| Project | Engineering question | Open the tests |
| --- | --- | --- |
| [ai.finance](https://github.com/lakshya2508/cfo) · Python | Why can the same volume spike measure 3.00× or 2.73×? | [Six volume tests](https://github.com/lakshya2508/cfo/blob/master/apps/api/tests/test_volume_baselines.py) |
| [Vakil AI](https://github.com/lakshya2508/Vakil_AI) · TypeScript | How does the API limit requests independently for each client? | [Four rate limiter tests](https://github.com/lakshya2508/Vakil_AI/blob/main/checks/rate-limit.test.mjs) |

Both READMEs include commands to run these checks without API keys or a database.

## Zwing · From booking to dispatch

I built separate Android apps for customers and drivers, a dispatch dashboard and a Python API with PostgreSQL. Two questions shaped the booking flow.

**What if the rider taps twice after a slow response?** The server uses a unique key for each booking request from a rider. Retrying the same request lets the app recover the booking without creating a second ride.

**What if two drivers accept at the same time?** The backend processes dispatch changes one at a time and checks whether the offer is still available. This keeps one ride assigned to one driver. The trade-off is that other dispatch updates wait their turn, a limitation I’d measure before expanding the pilot.

**[Run the dispatch experiment](https://github.com/lakshya2508/lakshya2508/blob/main/zwing/dispatch_demo.py)** · In 100 local SQLite simulations, two drivers competed for each ride. Exactly one won every time. [See the pilot architecture, trade-offs and fare projections](https://github.com/lakshya2508/lakshya2508/tree/main/zwing).

### A dispatch test I ran

I tested the auto-booking rules with the hosted handler in an offline harness. The test used simulated routing, in-memory storage and a two-kilometre fixture. It exercises a separate implementation from the Python and PostgreSQL pilot above.

| Check | Observed result |
| --- | --- |
| Auto quote | ₹55 under the test tariff |
| Bike driver attempts to accept the auto trip | No eligible offer and HTTP 409 on direct acceptance |
| Eligible auto driver accepts and arrives | Customer state shows the assigned driver and pickup PIN |
| Driver verifies the PIN and completes the ride | Customer history reports `completed` |

**Next test:** interrupt connectivity just after a booking reaches the server. Check that reconnecting returns the same ride on both phones. [Ask me for a walkthrough](https://www.linkedin.com/in/lakshya-kucheriya-55276025a/).

**Coding practice** · [CodeChef](https://www.codechef.com/users/lakshya_2508) · [HackerRank](https://www.hackerrank.com/profile/lakshkucheriya21) · [GeeksforGeeks](https://www.geeksforgeeks.org/user/lakshkuchewt9c/)

## Other projects

| Project | Problem | Engineering approach |
| --- | --- | --- |
| RenewGuard AI | When does a contract need attention? | Separate the notice deadline from expiry and compare sample invoices with contract limits in n8n. |
| PitchTrace | Can a phone locate a cricket ball? | The prototype located it in 25 of 30 labelled still images. Continuous tracking remains experimental. |

## Experience

- **Neume Digital** · n8n Automation Intern. Built the RenewGuard AI workflow and wrote JavaScript to check contract deadlines and invoice discrepancies. Contributed to the wider application with the team.
- **Pantech Prolabs India** · Full-stack development intern. Connected React forms to PostgreSQL through REST APIs.
- **Trioclust** · Business Development Representative (July–August 2024). Analysed market research in Excel and documented stakeholder requirements.
- **Devothon 2025** · First runner-up with SMARTWASTE among more than 150 teams across Maharashtra.

**Tools I use** · Python, SQL, PostgreSQL, JavaScript, React, TypeScript, Android, TensorFlow Lite and n8n.

---

<details>
<summary>Running the React app in this repository</summary>

# Getting Started with Create React App

This project was bootstrapped with [Create React App](https://github.com/facebook/create-react-app).

## Available Scripts

In the project directory, you can run:

### `npm start`

Runs the app in the development mode.\
Open [http://localhost:3000](http://localhost:3000) to view it in your browser.

The page will reload when you make changes.\
You may also see any lint errors in the console.

### `npm test`

Launches the test runner in the interactive watch mode.\
See the section about [running tests](https://facebook.github.io/create-react-app/docs/running-tests) for more information.

### `npm run build`

Builds the app for production to the `build` folder.\
It correctly bundles React in production mode and optimizes the build for the best performance.

The build is minified and the filenames include the hashes.\
Your app is ready to be deployed!

See the section about [deployment](https://facebook.github.io/create-react-app/docs/deployment) for more information.

### `npm run eject`

**Note: this is a one-way operation. Once you `eject`, you can't go back!**

If you aren't satisfied with the build tool and configuration choices, you can `eject` at any time. This command will remove the single build dependency from your project.

Instead, it will copy all the configuration files and the transitive dependencies (webpack, Babel, ESLint, etc) right into your project so you have full control over them. All of the commands except `eject` will still work, but they will point to the copied scripts so you can tweak them. At this point you're on your own.

You don't have to ever use `eject`. The curated feature set is suitable for small and middle deployments, and you shouldn't feel obligated to use this feature. However we understand that this tool wouldn't be useful if you couldn't customize it when you are ready for it.

## Learn More

You can learn more in the [Create React App documentation](https://facebook.github.io/create-react-app/docs/getting-started).

To learn React, check out the [React documentation](https://reactjs.org/).

### Code Splitting

This section has moved here: [https://facebook.github.io/create-react-app/docs/code-splitting](https://facebook.github.io/create-react-app/docs/code-splitting)

### Analyzing the Bundle Size

This section has moved here: [https://facebook.github.io/create-react-app/docs/analyzing-the-bundle-size](https://facebook.github.io/create-react-app/docs/analyzing-the-bundle-size)

### Making a Progressive Web App

This section has moved here: [https://facebook.github.io/create-react-app/docs/making-a-progressive-web-app](https://facebook.github.io/create-react-app/docs/making-a-progressive-web-app)

### Advanced Configuration

This section has moved here: [https://facebook.github.io/create-react-app/docs/advanced-configuration](https://facebook.github.io/create-react-app/docs/advanced-configuration)

### Deployment

This section has moved here: [https://facebook.github.io/create-react-app/docs/deployment](https://facebook.github.io/create-react-app/docs/deployment)

### `npm run build` fails to minify

This section has moved here: [https://facebook.github.io/create-react-app/docs/troubleshooting#npm-run-build-fails-to-minify](https://facebook.github.io/create-react-app/docs/troubleshooting#npm-run-build-fails-to-minify)

</details>
