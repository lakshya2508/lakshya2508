# Lakshya Rupesh Kucheriya

**Software engineering · Computer vision · Data science**  
B.E. Information Technology, Sipna College of Engineering & Technology · Class of 2027

I build Android and web applications. I’m looking for internships and graduate roles where I can work on software that turns video or data into useful decisions.

[Message me on LinkedIn](https://www.linkedin.com/in/lakshya-kucheriya-55276025a/) · [Explore Vakil AI](https://github.com/lakshya2508/Vakil_AI) · [Explore ai.finance](https://github.com/lakshya2508/cfo)

## Selected work

| Project | Problem | Engineering approach |
| --- | --- | --- |
| PitchTrace | Where is the cricket ball in a crowded frame? | Rank candidate regions with a neural network, then check size and motion. |
| [Vakil AI](https://github.com/lakshya2508/Vakil_AI) | How can a reader check a generated legal summary? | Pair structured summaries with access to India Code and Supreme Court judgments. |
| [ai.finance](https://github.com/lakshya2508/cfo) | Is trading volume unusual for this stock? | Compare each observation with the previous 20 periods using synthetic data for five stocks. |

## Engineering note · PitchTrace

A detector can find a ball in one frame and still lose it during a delivery. I tested those two tasks separately.

- **Still images** — On 30 labelled images, the detector located the ball in 25, picked the wrong region in four and returned no prediction in one.
- **Video** — Three real clips yielded no complete ball paths. The next test is to label consecutive frames and measure where the tracker loses the ball.
- **Pose analysis** — I integrated MoveNet with TensorFlow Lite on Android. The app requires six usable readings across nine samples before reporting a motion metric.

## Experience

- **Pantech Prolabs India** · Full-stack development intern. Connected React forms to PostgreSQL through REST APIs.
- **Trioclust** · Business analyst intern. Analysed market research in Excel and documented stakeholder requirements.
- **Devothon 2025** · Second place.

**Tools I use** · Python, SQL, PostgreSQL, React, TypeScript, Android, TensorFlow Lite and n8n.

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
