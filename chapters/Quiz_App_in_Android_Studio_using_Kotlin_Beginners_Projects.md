# Quiz App in Android Studio using Kotlin ｜ Beginners Projects

This chapter guides you through creating a simple quiz application in Android Studio using Kotlin. While it's a basic app without complex features, it covers fundamental Android development concepts like UI design, data management, and event handling.

## 1. Project Overview and Features

Our quiz app is designed to be straightforward and user-friendly. Here's a quick look at its core functionalities:

*   **Question Display:** Shows one question at a time with multiple-choice options.
*   **Answer Feedback:**
    *   If the answer is **incorrect**, the selected option button turns **red**, and the correct option button turns **green**.
    *   If the answer is **correct**, the selected option button turns **green**.
*   **Automatic Progression:** Automatically moves to the next question after an answer is submitted.
*   **Score Display:** At the end of the quiz, a toast message displays the user's score (e.g., "Your score: 2 out of 3").
*   **Quiz Restart:** A "Restart Quiz" button becomes available at the end, allowing users to play again from the beginning.

The focus of this project is on understanding the core logic rather than intricate design, making it ideal for beginners.

## 2. Project Setup: Prerequisites

Before diving into the code, let's set up our Android Studio project and configure necessary resources.

### 2.1 Create a New Project

1.  Open Android Studio.
2.  Select `New Project`.
3.  Choose `Empty Views Activity`.
4.  Click `Next`.
5.  Name the application `Quiz App`.
6.  Click `Finish`.

### 2.2 Configure `colors.xml`

Navigate to `res/values/colors.xml` and add the following custom colors. These will be used for button backgrounds and themes.

```xml
<?xml version="1.0" encoding="utf-8"?>
<resources>
    <!-- Default colors -->
    <color name="purple_200">#FFBB86FC</color>
    <color name="purple_500">#FF6200EE</color>
    <color name="purple_700">#FF3700B3</color>
    <color name="teal_200">#FF03DAC5</color>
    <color name="teal_700">#FF018786</color>
    <color name="black">#FF000000</color>
    <color name="white">#FFFFFFFF</color>

    <!-- Custom colors -->
    <color name="navy_blue">#323B60</color>
    <color name="pink">#E05D5D</color>
</resources>
```

### 2.3 Modify `themes.xml`

Open `res/values/themes.xml` (and `themes.xml (night)`) and modify the `Theme.QuizApp` style to use our custom `navy_blue` color for the primary theme and status bar.

```xml
<resources xmlns:tools="http://schemas.android.com/tools">
    <!-- Base application theme. -->
    <style name="Theme.QuizApp" parent="Theme.MaterialComponents.DayNight.NoActionBar">
        <!-- Primary brand color. -->
        <item name="colorPrimary">@color/navy_blue</item>
        <item name="colorPrimaryVariant">@color/navy_blue</item>
        <item name="colorOnPrimary">@color/white</item>
        <!-- Secondary brand color. -->
        <item name="colorSecondary">@color/teal_200</item>
        <item name="colorSecondaryVariant">@color/teal_700</item>
        <item name="colorOnSecondary">@color/black</item>
        <!-- Status bar color. -->
        <item name="android:statusBarColor">?attr/colorPrimaryVariant</item>
        <!-- Customize your theme here. -->
    </style>
</resources>
```

### 2.4 Enable View Binding in `build.gradle (app)`

View Binding simplifies interacting with UI elements by generating a binding class for each XML layout file. Open your module-level `build.gradle` (usually `app/build.gradle`) and add the `buildFeatures` block inside the `android` block.

```gradle
android {
    // ... other configurations

    buildFeatures {
        viewBinding true
    }
}
```

After adding this, click `Sync Now` in the top right corner of Android Studio to apply the changes.

### 2.5 Background Image (Optional)

For a more presentable app, a background image can be added. This project uses a custom background for visual appeal, but it's not strictly necessary for the core logic. In a real-world scenario, backgrounds are often handled using XML drawables or Jetpack Compose for better adaptability.

With these prerequisites in place, we're ready to design the user interface.

## 3. Designing the User Interface (`activity_main.xml`)

Our UI will consist of a `TextView` to display questions, three `Buttons` for answer options, and one `Button` to restart the quiz. We'll use `LinearLayout` as our parent layout for simplicity.

Open `res/layout/activity_main.xml` and replace its content with the following. Remember, while `LinearLayout` is used here, `ConstraintLayout` offers more flexibility for complex designs. Adjust margins as needed for different screen sizes.

```xml
<?xml version="1.0" encoding="utf-8"?>
<LinearLayout
    xmlns:android="http://schemas.android.com/apk/res/android"
    xmlns:tools="http://schemas.android.com/tools"
    android:layout_width="match_parent"
    android:layout_height="match_parent"
    android:orientation="vertical"
    android:gravity="center_horizontal"
    android:background="@drawable/your_background_image" <!-- Replace with your background drawable -->
    tools:context=".MainActivity">

    <LinearLayout
        android:layout_width="match_parent"
        android:layout_height="wrap_content"
        android:orientation="vertical"
        android:gravity="center_horizontal"
        android:layout_marginTop="50dp"
        android:layout_marginStart="20dp"
        android:layout_marginEnd="20dp"
        android:padding="16dp"
        android:background="@android:color/white"
        android:elevation="4dp"
        android:translationZ="4dp">

        <TextView
            android:id="@+id/questionText"
            android:layout_width="wrap_content"
            android:layout_height="wrap_content"
            android:text="Question goes here?"
            android:textSize="20sp"
            android:textColor="@android:color/black"
            android:textStyle="bold"
            android:layout_marginBottom="24dp"
            android:textAlignment="center"/>

        <Button
            android:id="@+id/optionOneButton"
            android:layout_width="match_parent"
            android:layout_height="wrap_content"
            android:text="Option 1"
            android:backgroundTint="@color/navy_blue"
            android:textColor="@android:color/white"
            android:layout_marginBottom="12dp"/>

        <Button
            android:id="@+id/optionTwoButton"
            android:layout_width="match_parent"
            android:layout_height="wrap_content"
            android:text="Option 2"
            android:backgroundTint="@color/navy_blue"
            android:textColor="@android:color/white"
            android:layout_marginBottom="12dp"/>

        <Button
            android:id="@+id/optionThreeButton"
            android:layout_width="match_parent"
            android:layout_height="wrap_content"
            android:text="Option 3"
            android:backgroundTint="@color/navy_blue"
            android:textColor="@android:color/white"/>

    </LinearLayout>

    <Button
        android:id="@+id/restartButton"
        android:layout_width="wrap_content"
        android:layout_height="wrap_content"
        android:text="Restart Quiz"
        android:layout_marginTop="30dp"
        android:backgroundTint="@color/pink"
        android:textColor="@android:color/white"
        android:enabled="false"/>

</LinearLayout>
```

**Key UI Elements:**

*   **`questionText` (TextView):** Displays the current quiz question.
*   **`optionOneButton`, `optionTwoButton`, `optionThreeButton` (Buttons):** Represent the three answer choices for each question.
*   **`restartButton` (Button):** Appears at the end of the quiz to allow users to restart. Initially, `android:enabled="false"` keeps it disabled.

## 4. Backend Logic (`MainActivity.kt`)

The core functionality of our quiz app resides in `MainActivity.kt`. We'll implement this logic in 12 structured steps to ensure clarity and ease of understanding.

### 4.1 Overview of 12 Steps

1.  Set up View Binding.
2.  Create question, options, and answer arrays.
3.  Create `currentQuestionIndex` and `score` variables.
4.  Create `correctButtonColors` method.
5.  Create `wrongButtonColors` method.
6.  Create `resetButtonColors` method.
7.  Create `showResult` method.
8.  Create `displayQuestion` method.
9.  Create `checkAnswer` method.
10. Create `restartQuiz` method.
11. Call `displayQuestion` method (inside `onCreate`).
12. Call methods inside `setOnClickListener`s.

Let's implement these steps one by one.

### 4.2 Step 1: Set up Binding

First, declare and initialize the binding object in your `MainActivity.kt`. This allows you to easily access UI elements without `findViewById`.

```kotlin
package com.example.quizapp

import android.graphics.Color
import android.os.Bundle
import android.os.Handler
import android.os.Looper
import android.widget.Button
import android.widget.Toast
import androidx.appcompat.app.AppCompatActivity
import com.example.quizapp.databinding.ActivityMainBinding // Ensure this import is correct

class MainActivity : AppCompatActivity() {

    private lateinit var binding: ActivityMainBinding

    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        // Initialize binding
        binding = ActivityMainBinding.inflate(layoutInflater)
        setContentView(binding.root)

        // ... rest of the onCreate method will go here
    }
}
```

### 4.3 Step 2: Create Questions, Options, and Answer Arrays

These arrays will hold all the quiz data. The options array is a 2D array, where each inner array contains the options for a specific question. The `correctAnswers` array stores the *index* of the correct answer within its respective options array.

```kotlin
// Inside MainActivity class, above onCreate()
private val questions = arrayOf(
    "Which database is commonly used with Android for local storage?",
    "What does API stand for in Android Development?",
    "When was the first public release of Android?"
)

private val options = arrayOf(
    arrayOf("MySQL", "SQLite", "Firebase"),
    arrayOf("Application Programming Interface", "Advanced Personal Integration", "Android Project Initiative"),
    arrayOf("2003", "2005", "2008")
)

// Correct answer indices for each question within its options array
// 0: First option, 1: Second option, 2: Third option
private val correctAnswers = arrayOf(1, 0, 2)
```

**Understanding `correctAnswers`:**
*   For the first question, "SQLite" is at index `1` in its options array `["MySQL", "SQLite", "Firebase"]`.
*   For the second question, "Application Programming Interface" is at index `0` in its options array `["Application Programming Interface", "Advanced Personal Integration", "Android Project Initiative"]`.
*   For the third question, "2008" is at index `2` in its options array `["2003", "2005", "2008"]`.

### 4.4 Step 3: Create `currentQuestionIndex` and `score` Variables

These variables track the user's progress through the quiz and their score.

```kotlin
// Inside MainActivity class, above onCreate()
private var currentQuestionIndex = 0
private var score = 0
```

### 4.5 Step 4: Create `correctButtonColors` Method

This method changes the background color of a button to green, indicating a correct answer. It uses a `when` expression to target the correct button based on its index.

```kotlin
// Inside MainActivity class, after onCreate()
private fun correctButtonColors(buttonIndex: Int) {
    when (buttonIndex) {
        0 -> binding.optionOneButton.setBackgroundColor(Color.GREEN)
        1 -> binding.optionTwoButton.setBackgroundColor(Color.GREEN)
        2 -> binding.optionThreeButton.setBackgroundColor(Color.GREEN)
    }
}
```

### 4.6 Step 5: Create `wrongButtonColors` Method

Similar to `correctButtonColors`, this method changes a button's background to red for an incorrect answer.

```kotlin
// Inside MainActivity class
private fun wrongButtonColors(buttonIndex: Int) {
    when (buttonIndex) {
        0 -> binding.optionOneButton.setBackgroundColor(Color.RED)
        1 -> binding.optionTwoButton.setBackgroundColor(Color.RED)
        2 -> binding.optionThreeButton.setBackgroundColor(Color.RED)
    }
}
```

### 4.7 Step 6: Create `resetButtonColors` Method

This method reverts all option buttons to their original `navy_blue` color, preparing them for the next question. Since `setBackgroundColor` has limited direct color choices, we use `Color.rgb()` to specify our `navy_blue`.

```kotlin
// Inside MainActivity class
private fun resetButtonColors() {
    val navyBlue = Color.rgb(50, 59, 96) // RGB for #323B60
    binding.optionOneButton.setBackgroundColor(navyBlue)
    binding.optionTwoButton.setBackgroundColor(navyBlue)
    binding.optionThreeButton.setBackgroundColor(navyBlue)
}
```

### 4.8 Step 7: Create `showResult` Method

This method displays the final score as a `Toast` message and enables the "Restart Quiz" button.

```kotlin
// Inside MainActivity class
private fun showResult() {
    Toast.makeText(this, "Your score: $score out of ${questions.size}", Toast.LENGTH_LONG).show()
    binding.restartButton.isEnabled = true
}
```

### 4.9 Step 8: Create `displayQuestion` Method

This method populates the `TextView` with the current question and the `Buttons` with their respective options. It also calls `resetButtonColors()` to ensure the buttons are correctly colored for the new question.

```kotlin
// Inside MainActivity class
private fun displayQuestion() {
    binding.questionText.text = questions[currentQuestionIndex]
    binding.optionOneButton.text = options[currentQuestionIndex][0]
    binding.optionTwoButton.text = options[currentQuestionIndex][1]
    binding.optionThreeButton.text = options[currentQuestionIndex][2]
    resetButtonColors() // Reset button colors for the new question
}
```

### 4.10 Step 9: Create `checkAnswer` Method

This is a crucial method that determines if the selected answer is correct, updates the score, provides visual feedback, and handles the transition to the next question or the result display.

```kotlin
// Inside MainActivity class
private fun checkAnswer(selectedAnswerIndex: Int) {
    val correctAnswerIndex = correctAnswers[currentQuestionIndex]

    if (selectedAnswerIndex == correctAnswerIndex) {
        score++
        correctButtonColors(selectedAnswerIndex) // Highlight correct selected answer
    } else {
        wrongButtonColors(selectedAnswerIndex) // Highlight incorrect selected answer
        correctButtonColors(correctAnswerIndex) // Also highlight the true correct answer
    }

    // Move to next question or show result after a delay
    Handler(Looper.getMainLooper()).postDelayed({
        if (currentQuestionIndex < questions.size - 1) {
            currentQuestionIndex++
            displayQuestion()
        } else {
            showResult()
        }
    }, 1000) // 1 second delay
}
```

**Logic Breakdown:**
*   It compares the `selectedAnswerIndex` with the `correctAnswerIndex` for the current question.
*   If correct, the `score` is incremented, and the selected button turns green.
*   If incorrect, the selected button turns red, and the *correct* answer button also turns green to show the user what the right answer was.
*   A `Handler` with a 1-second delay ensures the user sees the color feedback before moving on.
*   It checks if there are more questions (`currentQuestionIndex < questions.size - 1`). If so, it increments the index and calls `displayQuestion()`.
*   If all questions are answered, `showResult()` is called.

### 4.11 Step 10: Create `restartQuiz` Method

This method resets the quiz state, allowing the user to start over.

```kotlin
// Inside MainActivity class
private fun restartQuiz() {
    currentQuestionIndex = 0
    score = 0
    displayQuestion()
    binding.restartButton.isEnabled = false // Disable restart button until quiz ends again
}
```

### 4.12 Step 11: Call `displayQuestion` Method

Initialize the quiz by calling `displayQuestion()` when the activity is created.

```kotlin
// Inside MainActivity's onCreate() method
override fun onCreate(savedInstanceState: Bundle?) {
    super.onCreate(savedInstanceState)
    binding = ActivityMainBinding.inflate(layoutInflater)
    setContentView(binding.root)

    displayQuestion() // Call to display the first question
}
```

### 4.13 Step 12: Set `OnClickListener`s

Finally, attach `OnClickListener`s to our buttons to trigger the `checkAnswer` and `restartQuiz` methods when they are clicked. This goes inside `onCreate()` as well, after `displayQuestion()`.

```kotlin
// Inside MainActivity's onCreate() method, after displayQuestion()
binding.optionOneButton.setOnClickListener { checkAnswer(0) }
binding.optionTwoButton.setOnClickListener { checkAnswer(1) }
binding.optionThreeButton.setOnClickListener { checkAnswer(2) }
binding.restartButton.setOnClickListener { restartQuiz() }
```

## 5. Running the App

Now that all the code is in place, run your application on an emulator or a physical device.

You should see the first question with three options.
*   Clicking an option will highlight it red (if incorrect) or green (if correct), and the correct answer will also be highlighted green if your choice was wrong.
*   After a short delay, the app will automatically move to the next question.
*   Once all questions are answered, a toast message will show your final score, and the "Restart Quiz" button will become enabled.
*   Clicking "Restart Quiz" will reset the quiz to the first question, allowing you to play again.

This simple quiz app demonstrates fundamental Android development concepts, including UI interaction, state management, and basic logic flow, making it an excellent starting point for beginners.