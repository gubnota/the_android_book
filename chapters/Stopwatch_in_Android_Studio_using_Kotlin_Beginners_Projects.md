# Stopwatch in Android Studio using Kotlin ｜ Beginners Projects

This chapter guides you through the process of building a functional stopwatch application in Android Studio using Kotlin. This project is part of our "Beginner Project" series, designed to introduce fundamental Android development concepts in a practical way.

## 1. Introduction to the Stopwatch Project

In this project, we will create a simple yet effective stopwatch. The application will feature a display for the elapsed time and three essential control buttons: **Start**, **Stop**, and **Reset**. We'll cover everything from setting up the project to implementing the core logic for the timer.

To begin, launch Android Studio and create a new project. Select the "Empty Views Activity" template, click "Next," name your application "stopwatch," and then click "OK" to finalize the project creation.

## 2. Initial Setup and Prerequisites

Before diving into the user interface and logic, we'll perform some essential setup steps to prepare our project.

### 2.1. Customizing Colors (`colors.xml`)

First, let's define a custom color for our app. Navigate to `app/src/main/res/values/colors.xml`. Duplicate an existing color line (using `Ctrl + D` on Windows/Linux or `Cmd + D` on macOS) and add the following color definition:

```xml
<color name="navy_blue">#323b60</color>
```

### 2.2. Theming the App (`themes.xml`)

Next, we'll configure the app's theme using our newly defined color. Open `app/src/main/res/values/themes.xml`. Locate and uncomment the line related to `colorPrimary`. You can do this by selecting the line and pressing `Ctrl + Shift + /` (Windows/Linux) or `Cmd + Shift + /` (macOS).

Modify the theme attributes as follows:

```xml
<item name="colorPrimary">@color/navy_blue</item>
<item name="colorPrimaryVariant">@color/navy_blue</item>
<item name="android:statusBarColor">@color/navy_blue</item>
```

These lines set the primary color, its variant, and the status bar color to our `navy_blue`.

### 2.3. Enabling View Binding (`build.gradle` - app module)

View Binding is a feature that allows you to more easily write code that interacts with views. It generates a binding class for each XML layout file, providing direct references to views with IDs, eliminating the need for `findViewById`.

Open your module-level `build.gradle` file (typically `app/build.gradle`). Inside the `android { ... }` block, add the following configuration:

```gradle
buildFeatures {
    viewBinding true
}
```

After adding this, click "Sync Now" in the top-right corner of Android Studio to apply the changes.

### 2.4. App Background (Optional)

To enhance the app's visual appeal, a custom background can be used. For this project, a pre-designed background image created in Canva will be copied into the `drawable` folder. This background is intended to accommodate the timer display at the top and the control buttons at the bottom.

While we're using a pre-made image here, you are encouraged to experiment and create your own backgrounds using XML drawables or leverage Jetpack Compose for more dynamic UIs.

## 3. Designing the User Interface (`activity_main.xml`)

Now, let's design the layout for our stopwatch in `activity_main.xml`. The UI will consist of a `TextView` to display the timer and three `Button` elements for control.

Open `app/src/main/res/layout/activity_main.xml`. We will use a `LinearLayout` as the root element to arrange our components vertically.

```xml
<LinearLayout
    xmlns:android="http://schemas.android.com/apk/res/android"
    xmlns:tools="http://schemas.android.com/tools"
    android:layout_width="match_parent"
    android:layout_height="match_parent"
    android:orientation="vertical"
    android:gravity="center_vertical"
    android:background="@drawable/stopwatch_background"
    tools:context=".MainActivity">

    <!-- Timer TextView -->
    <TextView
        android:id="@+id/timer_text"
        android:layout_width="wrap_content"
        android:layout_height="wrap_content"
        android:text="00:00:00"
        android:textSize="50sp"
        android:textColor="@android:color/white"
        android:layout_gravity="center_horizontal"
        android:layout_marginBottom="50dp" />

    <!-- Buttons Layout -->
    <RelativeLayout
        android:layout_width="match_parent"
        android:layout_height="wrap_content"
        android:layout_marginStart="20dp"
        android:layout_marginEnd="20dp">

        <!-- Start Button -->
        <Button
            android:id="@+id/start_button"
            android:layout_width="170dp"
            android:layout_height="wrap_content"
            android:text="Start"
            android:layout_alignParentStart="true"
            android:layout_marginStart="10dp"
            android:backgroundTint="@color/navy_blue"
            android:textColor="@android:color/white"
            android:padding="15dp"/>

        <!-- Stop Button -->
        <Button
            android:id="@+id/stop_button"
            android:layout_width="170dp"
            android:layout_height="wrap_content"
            android:text="Stop"
            android:layout_alignParentEnd="true"
            android:layout_marginEnd="10dp"
            android:enabled="false"
            android:backgroundTint="@color/navy_blue"
            android:textColor="@android:color/white"
            android:padding="15dp"/>

        <!-- Reset Button -->
        <Button
            android:id="@+id/reset_button"
            android:layout_width="match_parent"
            android:layout_height="wrap_content"
            android:text="Reset"
            android:layout_below="@id/start_button"
            android:layout_marginTop="20dp"
            android:layout_marginStart="10dp"
            android:layout_marginEnd="10dp"
            android:enabled="false"
            android:backgroundTint="@color/navy_blue"
            android:textColor="@android:color/white"
            android:padding="15dp"/>

    </RelativeLayout>

</LinearLayout>
```

**Key Layout Details:**

*   **Root `LinearLayout`**: Configured with `orientation="vertical"` and `gravity="center_vertical"` to center content vertically. The `background` attribute links to our custom background.
*   **Timer `TextView`**:
    *   Given the ID `timer_text`.
    *   Set to `wrap_content` for width and height.
    *   Initial text is "00:00:00".
    *   Styled with a large text size and white color.
*   **Buttons `RelativeLayout`**: This layout is used to position the buttons strategically: two side-by-side (Start and Stop) and one below them (Reset).
    *   **Start Button**: Has an ID `start_button`. It's positioned to the start of the `RelativeLayout`.
    *   **Stop Button**: Has an ID `stop_button`. It's positioned to the end of the `RelativeLayout`. Critically, it is initially `android:enabled="false"` because it should only be active when the timer is running.
    *   **Reset Button**: Has an ID `reset_button`. It's positioned `below` the start button (`layout_below="@id/start_button"`) and spans the full width. It is also initially `android:enabled="false"`.

**Layout Recommendation**: While `LinearLayout` is used here for simplicity, for more complex or responsive UIs, `ConstraintLayout` is generally recommended due to its powerful positioning capabilities that adapt better to different screen sizes. Feel free to experiment with it.

## 4. Implementing the Stopwatch Logic (`MainActivity.kt`)

The core functionality of our stopwatch resides in `MainActivity.kt`. Here, we'll delve into the concepts of `Handler` and `Runnable`, which are crucial for managing timed events in Android.

Our implementation will be divided into six distinct steps:

1.  Set up View Binding.
2.  Deal with `Handler` and `Runnable`.
3.  Create the `startTimer()` method.
4.  Create the `stopTimer()` method.
5.  Create the `resetTimer()` method.
6.  Call all three methods in their respective button `OnClickListener`s.

### 4.1. Step 1: Setting up View Binding

Inside your `MainActivity.kt` file, declare and initialize the View Binding object. This replaces the need for `findViewById`.

```kotlin
class MainActivity : AppCompatActivity() {

    private lateinit var binding: ActivityMainBinding // Declare binding object

    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        binding = ActivityMainBinding.inflate(layoutInflater) // Initialize binding
        setContentView(binding.root) // Set the content view to the root of the binding
    }
}
```

**Understanding View Binding**: As discussed earlier, View Binding directly provides references to views defined in your layout XML. Instead of repeatedly calling `findViewById(R.id.some_id)`, you can simply access views using `binding.someId`, where `someId` corresponds to the `android:id` you defined in your XML. This makes your code cleaner and type-safe.

### 4.2. Step 2: Understanding Handler and Runnable

This is a critical step where we set up the mechanism for our timer. All the following declarations will typically be made as member variables within your `MainActivity` class, outside of the `onCreate` method, to make them accessible to other methods.

*   **`isRunning` (Boolean):** This variable tracks the current state of our stopwatch.
    ```kotlin
    private var isRunning = false // Tracks if the timer is currently active
    ```
    Initially, the timer is not running, so `isRunning` is set to `false`.

*   **`timerSeconds` (Int):** This integer variable will store the total number of seconds that have elapsed since the timer started or was last reset.
    ```kotlin
    private var timerSeconds = 0 // Stores the elapsed seconds
    ```
    It's initialized to `0`.

*   **`handler` (Handler):** A `Handler` is used to schedule and run a `Runnable` on a specific thread. For UI updates, it's essential to schedule on the main UI thread.
    ```kotlin
    private val handler = Handler(Looper.getMainLooper()) // Operates on the main UI thread
    ```
    In technical terms, a **thread** is a background process that can run independently, separate from the main UI thread, which is responsible for updating the user interface.

*   **`runnable` (Runnable):** A `Runnable` is an interface that defines a single method, `run()`. The code inside this `run()` method will be executed by the `Handler` at specified intervals.
    ```kotlin
    private val runnable: Runnable = object : Runnable {
        override fun run() {
            // Timer logic goes here
        }
    }
    ```
    An **interface** in Kotlin is like a contract that defines a set of methods and properties that a class must implement. Here, we're using an anonymous object to implement the `Runnable` interface.

Now, let's fill in the `run()` function with the actual timer logic:

```kotlin
private val runnable: Runnable = object : Runnable {
    override fun run() {
        timerSeconds++ // Increment elapsed seconds

        // Calculate hours, minutes, and seconds
        val hours = timerSeconds / 3600
        val minutes = (timerSeconds % 3600) / 60
        val seconds = timerSeconds % 60

        // Format the time string (e.g., "00:00:00")
        val time = String.format("%02d:%02d:%02d", hours, minutes, seconds)

        // Update the TextView with the formatted time
        binding.timerText.text = time

        // Schedule the runnable to run again after 1 second (1000 milliseconds)
        handler.postDelayed(this, 1000)
    }
}
```

**Explanation of `run()` function:**

*   `timerSeconds++`: Increments the `timerSeconds` variable by one every time this function is executed.
*   **Time Calculation**: Standard arithmetic is used to derive hours, minutes, and seconds from the total `timerSeconds`.
*   **Time Formatting**: `String.format("%02d:%02d:%02d", hours, minutes, seconds)` is used to format the time.
    *   `%02d`: This format specifier ensures that the integer (`d`) is formatted to take up at least two digits, padding with a leading zero if necessary (e.g., `5` becomes `05`).
    *   This is similar to `%2f` used for floats in previous projects, but for integers.
*   `binding.timerText.text = time`: Updates the `TextView` on the UI with the newly formatted time string.
*   `handler.postDelayed(this, 1000)`: This is the core of the continuous timer. It tells the `handler` to re-execute *this* `runnable` object after a delay of 1000 milliseconds (1 second). This creates the continuous ticking effect.

### 4.3. Step 3: `startTimer()` Method

This method will be responsible for initiating the stopwatch and managing the button states.

```kotlin
private fun startTimer() {
    if (!isRunning) { // Check if the timer is NOT already running
        handler.postDelayed(runnable, 1000) // Start the runnable after 1 second
        isRunning = true // Set the timer status to running

        // Disable the start button and enable stop/reset buttons
        binding.startButton.isEnabled = false
        binding.stopButton.isEnabled = true
        binding.resetButton.isEnabled = true
    }
}
```

**Logic Breakdown:**

*   `if (!isRunning)`: This condition checks if the `isRunning` variable is `false` (meaning the timer is not currently active). The `!` (not) operator negates the boolean value. This prevents the timer from being started multiple times if the "Start" button is pressed repeatedly while the timer is already running, which could lead to app crashes or unexpected behavior.
*   `handler.postDelayed(runnable, 1000)`: Posts the `runnable` to be executed after a 1-second delay, effectively starting the timer.
*   `isRunning = true`: Updates the status variable to `true`, indicating the timer is now active.
*   **Button State Management**: Once the timer starts, the "Start" button is disabled (`isEnabled = false`) to prevent re-starting. The "Stop" and "Reset" buttons, which were initially disabled in XML, are now enabled (`isEnabled = true`) as they become relevant.

### 4.4. Step 4: `stopTimer()` Method

This method will pause the stopwatch and adjust button states accordingly.

```kotlin
private fun stopTimer() {
    if (isRunning) { // Check if the timer is currently running
        handler.removeCallbacks(runnable) // Stop the runnable from executing
        isRunning = false // Set the timer status to stopped

        // Disable the stop button, enable the start button and change its text to "Resume"
        binding.stopButton.isEnabled = false
        binding.startButton.isEnabled = true
        binding.startButton.text = "Resume"
    }
}
```

**Logic Breakdown:**

*   `if (isRunning)`: This condition ensures that the stop action is only performed if the timer is actually running.
*   `handler.removeCallbacks(runnable)`: This crucial line tells the `handler` to stop any pending executions of our `runnable`. This effectively pauses the timer.
*   `isRunning = false`: Updates the status variable to `false`.
*   **Button State Management**: The "Stop" button is disabled. The "Start" button is re-enabled so the user can resume the timer, and its text is changed to "Resume" to indicate its new function.

### 4.5. Step 5: `resetTimer()` Method

This method will reset the stopwatch to its initial state (00:00:00) and reconfigure button states.

```kotlin
private fun resetTimer() {
    stopTimer() // First, stop the timer if it's running
    timerSeconds = 0 // Reset elapsed seconds to zero
    binding.timerText.text = "00:00:00" // Update the display to show "00:00:00"

    // Disable reset and stop buttons, enable start button, and reset start button text
    binding.resetButton.isEnabled = false
    binding.stopButton.isEnabled = false // Will also be set by stopTimer()
    binding.startButton.isEnabled = true
    binding.startButton.text = "Start"
}
```

**Logic Breakdown:**

*   `stopTimer()`: Calling `stopTimer()` first ensures that if the timer is running, it is halted, and the `isRunning` flag is set to `false`.
*   `timerSeconds = 0`: Resets our internal counter for elapsed seconds.
*   `binding.timerText.text = "00:00:00"`: Visually resets the timer display.
*   **Button State Management**: The "Reset" button is disabled. The "Stop" button is also disabled (either directly or by the `stopTimer()` call). The "Start" button is re-enabled, and its text is reset to "Start", preparing the stopwatch for a fresh start.

### 4.6. Step 6: Calling Methods in Button Listeners

Finally, we need to attach our `startTimer()`, `stopTimer()`, and `resetTimer()` methods to their respective button clicks. Place these lines inside the `onCreate` method, after your View Binding setup.

```kotlin
override fun onCreate(savedInstanceState: Bundle?) {
    super.onCreate(savedInstanceState)
    binding = ActivityMainBinding.inflate(layoutInflater)
    setContentView(binding.root)

    // Set OnClickListener for each button
    binding.startButton.setOnClickListener { startTimer() }
    binding.stopButton.setOnClickListener { stopTimer() }
    binding.resetButton.setOnClickListener { resetTimer() }
}
```

This completes all the necessary coding for our stopwatch application!

## 5. Running and Testing the Application

Now, it's time to run your application on an emulator or a physical device.

**Observe the following behavior:**

1.  **Initial State**: Upon launching the app, you will see that only the "Start" button is enabled. The timer display will show "00:00:00", and the "Stop" and "Reset" buttons will be disabled.
2.  **Clicking "Start"**:
    *   The timer will immediately begin counting up, updating every second.
    *   The "Start" button will become disabled.
    *   The "Stop" and "Reset" buttons will become enabled.
3.  **Clicking "Stop"**:
    *   The timer will pause at its current elapsed time.
    *   The "Stop" button will become disabled.
    *   The "Start" button will change its text to "Resume" and become enabled, allowing you to continue the timer from where it left off.
4.  **Clicking "Reset"**:
    *   The timer will immediately stop (if running).
    *   The timer display will reset to "00:00:00".
    *   The "Reset" and "Stop" buttons will become disabled.
    *   The "Start" button will change its text back to "Start" and become enabled, preparing the stopwatch for a new timing session.

You should find that the application works perfectly, accurately reflecting the desired stopwatch functionality.

## 6. Conclusion

Congratulations! You have successfully built a functional stopwatch application in Android Studio using Kotlin. Through this project, you've gained practical experience with:

*   Setting up Android projects.
*   Customizing app themes and colors.
*   Enabling and utilizing View Binding for efficient UI interaction.
*   Designing layouts with `LinearLayout` and `RelativeLayout`.
*   Implementing core logic using `Handler` and `Runnable` for timed events.
*   Managing UI element states (button enablement and text changes) dynamically.

If you have any further questions or encounter any issues with this project, please feel free to comment below. If you're new to the channel, consider subscribing for more beginner-friendly Android development tutorials. We'll see you in the next video!