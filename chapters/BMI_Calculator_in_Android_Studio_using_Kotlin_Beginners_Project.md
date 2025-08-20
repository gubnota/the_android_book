# BMI Calculator in Android Studio using Kotlin ｜ Beginners Project

Welcome to your first practical project in Android development using Kotlin! This chapter will guide you through creating a simple yet functional BMI (Body Mass Index) calculator application in Android Studio.

## Introduction to the BMI Calculator

A BMI calculator is a tool used to determine if a person is underweight, normal weight, or overweight based on their weight and height. It's a widely used health indicator. The calculation relies on a specific formula that we will implement in our Kotlin code.

## Project Preview

Before diving into the code, let's visualize what our final application will look like. The app will feature input fields for `weight` (in kilograms) and `height` (in centimeters). After entering these values, the user will click a "Calculate BMI" button. The app will then display the calculated BMI value and a category (e.g., "Normal Weight") based on standard BMI ranges. For example, entering a weight of 60 kg and a height of 160 cm might result in a BMI of 23.44, categorized as "Normal Weight."

This project is the first in a series designed to solidify your foundational Android Kotlin concepts, building upon the beginner series.

## Prerequisites and Setup

Let's begin by setting up our Android Studio project and configuring some essential elements.

### Creating a New Project

1.  Open Android Studio.
2.  Select "New Project."
3.  Choose the "Empty Views Activity" template.
4.  Click "Next."
5.  Name your application `BMI Calculator`.
6.  Click "Finish" or "OK" to create the project.

### Customizing Colors and Themes

To give our app a distinct look, we'll define a custom color and apply it to our theme.

1.  **Define a Custom Color:**
    *   Navigate to `app/res/values/colors.xml`.
    *   Duplicate an existing color line (e.g., `colorPrimary`) and name the new color `Navi` with the hex code `#323be60`. Your `colors.xml` should look something like this:

        ```xml
        <?xml version="1.0" encoding="utf-8"?>
        <resources>
            <!-- Existing colors -->
            <color name="purple_200">#FFBB86FC</color>
            <color name="purple_500">#FF6200EE</color>
            <color name="purple_700">#FF3700B3</color>
            <color name="teal_200">#FF03DAC5</color>
            <color name="teal_700">#FF018786</color>
            <color name="black">#FF000000</color>
            <color name="white">#FFFFFFFF</color>

            <!-- New custom color -->
            <color name="Navi">#323be60</color>
        </resources>
        ```

2.  **Apply Color to Theme:**
    *   Navigate to `app/res/values/themes/themes.xml`.
    *   Locate the `<style>` tag for your application theme.
    *   Modify `colorPrimary` and add `colorPrimaryVariant` and `android:statusBarColor` to use our new `Navi` color.

        ```xml
        <resources xmlns:tools="http://schemas.android.com/tools">
            <!-- Base application theme. -->
            <style name="Theme.BMICalculator" parent="Theme.MaterialComponents.DayNight.NoActionBar">
                <!-- Primary brand color. -->
                <item name="colorPrimary">@color/Navi</item>
                <item name="colorPrimaryVariant">@color/Navi</item>
                <item name="colorOnPrimary">@color/white</item>
                <!-- Secondary brand color. -->
                <item name="colorSecondary">@color/teal_200</item>
                <item name="colorSecondaryVariant">@color/teal_700</item>
                <item name="colorOnSecondary">@color/black</item>
                <!-- Status bar color. -->
                <item name="android:statusBarColor" tools:targetApi="l">?attr/colorPrimaryVariant</item>
                <!-- Customize your theme here. -->
            </style>
        </resources>
        ```

### Enabling View Binding

View Binding is a feature that allows you to more easily write code that interacts with views. It generates a binding class for each XML layout file, providing direct references to views with IDs, eliminating the need for `findViewById`.

1.  **Configure `build.gradle`:**
    *   Open `app/build.gradle` (Module: `app`).
    *   Inside the `android { ... }` block, add the `buildFeatures` block:

        ```gradle
        android {
            // ... other configurations
            buildFeatures {
                viewBinding true
            }
        }
        ```

2.  **Sync Project:** Click the "Sync Now" button that appears in the top right corner of Android Studio to apply the changes.

### Background Asset

For this project, we'll use a simple background image (e.g., created in Canva) to enhance the visual appeal. This image should be placed in the `drawable` folder (e.g., `res/drawable/your_background.png`). While you can create backgrounds using XML shapes or Jetpack Compose, for simplicity, we'll use a pre-made image here.

## Designing the User Interface (`activity_main.xml`)

Now, let's design the layout of our application in `activity_main.xml`. We will use a nested layout structure to achieve a clean and organized UI.

### Layout Structure Overview

Our UI will follow this nesting pattern:

*   **Parent Layout:** `LinearLayout` (vertical orientation) with the custom background.
    *   **Child 1:** `CardView` (to give an elevated look).
        *   **Child 1.1:** `LinearLayout` (horizontal orientation).
            *   **Child 1.1.1:** `LinearLayout` (vertical orientation, for Weight input).
                *   `TextView` (title: "Weight")
                *   `EditText` (for user to enter weight, ID: `weightEdit`)
            *   **Child 1.1.2:** `LinearLayout` (vertical orientation, for Height input).
                *   `TextView` (title: "Height")
                *   `EditText` (for user to enter height, ID: `heightEdit`)
    *   **Child 2:** `Button` (to trigger calculation, ID: `calculateBtn`).
    *   **Child 3:** `TextView` (to display the BMI result, ID: `resultText`).

### `activity_main.xml` Implementation

Clear any default `TextView` elements from `activity_main.xml`. Then, implement the structure as described above. Pay close attention to the `android:id` attributes, as these are crucial for referencing elements in Kotlin.

```xml
<?xml version="1.0" encoding="utf-8"?>
<LinearLayout xmlns:android="http://schemas.android.com/apk/res/android"
    xmlns:app="http://schemas.android.com/apk/res-auto"
    xmlns:tools="http://schemas.android.com/tools"
    android:layout_width="match_parent"
    android:layout_height="match_parent"
    android:orientation="vertical"
    android:background="@drawable/your_background_image"
    android:gravity="center"
    android:padding="16dp"
    tools:context=".MainActivity">

    <androidx.cardview.widget.CardView
        android:layout_width="match_parent"
        android:layout_height="wrap_content"
        app:cardCornerRadius="8dp"
        app:cardElevation="8dp"
        android:layout_margin="8dp">

        <LinearLayout
            android:layout_width="match_parent"
            android:layout_height="wrap_content"
            android:orientation="horizontal"
            android:padding="16dp"
            android:gravity="center">

            <!-- Weight Input Section -->
            <LinearLayout
                android:layout_width="0dp"
                android:layout_height="wrap_content"
                android:layout_weight="1"
                android:orientation="vertical"
                android:gravity="center"
                android:layout_marginEnd="8dp">

                <TextView
                    android:layout_width="wrap_content"
                    android:layout_height="wrap_content"
                    android:text="Weight (kg)"
                    android:textSize="18sp"
                    android:textStyle="bold"
                    android:textColor="@color/black" />

                <EditText
                    android:id="@+id/weightEdit"
                    android:layout_width="match_parent"
                    android:layout_height="wrap_content"
                    android:inputType="numberDecimal"
                    android:hint="e.g., 60"
                    android:gravity="center"
                    android:textSize="20sp" />

            </LinearLayout>

            <!-- Height Input Section -->
            <LinearLayout
                android:layout_width="0dp"
                android:layout_height="wrap_content"
                android:layout_weight="1"
                android:orientation="vertical"
                android:gravity="center"
                android:layout_marginStart="8dp">

                <TextView
                    android:layout_width="wrap_content"
                    android:layout_height="wrap_content"
                    android:text="Height (cm)"
                    android:textSize="18sp"
                    android:textStyle="bold"
                    android:textColor="@color/black" />

                <EditText
                    android:id="@+id/heightEdit"
                    android:layout_width="match_parent"
                    android:layout_height="wrap_content"
                    android:inputType="numberDecimal"
                    android:hint="e.g., 160"
                    android:gravity="center"
                    android:textSize="20sp" />

            </LinearLayout>

        </LinearLayout>
    </androidx.cardview.widget.CardView>

    <!-- Calculate Button -->
    <Button
        android:id="@+id/calculateBtn"
        android:layout_width="wrap_content"
        android:layout_height="wrap_content"
        android:text="Calculate BMI"
        android:layout_marginTop="16dp"
        android:paddingStart="24dp"
        android:paddingEnd="24dp"
        android:textSize="18sp"
        android:backgroundTint="@color/Navi"
        android:textColor="@color/white"/>

    <!-- Result Text View -->
    <TextView
        android:id="@+id/resultText"
        android:layout_width="wrap_content"
        android:layout_height="wrap_content"
        android:layout_marginTop="24dp"
        android:textSize="24sp"
        android:textStyle="bold"
        android:textColor="@color/black"
        android:gravity="center" />

</LinearLayout>
```

Remember to replace `@drawable/your_background_image` with the actual name of your background drawable (e.g., `@drawable/main_background`).

## Implementing the Logic in Kotlin (`MainActivity.kt`)

With the UI designed, let's move to `MainActivity.kt` to implement the core logic for our BMI calculator. We'll break down the implementation into five key steps.

### `MainActivity.kt` Overview

Here's a quick look at the logic flow we'll implement:

1.  **Set up View Binding:** Initialize the binding object to access UI elements.
2.  **Create `calculateBMI` Method:** Define a private function to encapsulate the BMI calculation logic.
3.  **Implement BMI Formula and Category Logic:** Inside `calculateBMI`, handle input validation, calculate BMI, and determine the category.
4.  **Set Output on Result Text View:** Display the calculated BMI and category.
5.  **Call `calculateBMI` on Button Click:** Trigger the calculation when the "Calculate BMI" button is pressed.

### Step 1: Setting up View Binding

In your `MainActivity.kt` file, set up View Binding in the `onCreate` method.

```kotlin
package com.example.bmicalculator

import androidx.appcompat.app.AppCompatActivity
import android.os.Bundle
import com.example.bmicalculator.databinding.ActivityMainBinding // Import the generated binding class
import kotlin.math.pow // Import pow for mathematical operations

class MainActivity : AppCompatActivity() {

    // Declare a lateinit variable for the binding object
    private lateinit var binding: ActivityMainBinding

    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)

        // Initialize the binding object
        binding = ActivityMainBinding.inflate(layoutInflater)

        // Set the content view to the root of the inflated layout
        setContentView(binding.root)

        // Rest of our logic will go here
    }
}
```

*   `private lateinit var binding: ActivityMainBinding`: This declares a variable `binding` of type `ActivityMainBinding`. `ActivityMainBinding` is the class generated by View Binding for `activity_main.xml`. `lateinit` means it will be initialized later, before use.
*   `ActivityMainBinding.inflate(layoutInflater)`: This inflates the `activity_main.xml` layout and creates an instance of the `ActivityMainBinding` class, which holds references to all views in the layout.
*   `setContentView(binding.root)`: This sets the root view of the inflated layout as the content view for the activity.

Now, instead of `findViewById`, you can directly access UI elements like `binding.weightEdit`, `binding.heightEdit`, `binding.calculateBtn`, and `binding.resultText`.

### Step 2: Creating `calculateBMI` Method

Next, create a private function `calculateBMI()` within your `MainActivity` class. This function will be responsible for getting the user inputs and processing them.

```kotlin
// ... inside MainActivity class ...

private fun calculateBMI() {
    // Retrieve text from EditTexts and convert them to nullable Float
    val weight = binding.weightEdit.text.toString().toFloatOrNull()
    val height = binding.heightEdit.text.toString().toFloatOrNull()

    // Further logic will be added here
}
```

*   `binding.weightEdit.text.toString()`: Retrieves the text entered in the `weightEdit` `EditText` as a `String`.
*   `.toFloatOrNull()`: This is a crucial method. It attempts to convert the `String` to a `Float`. If the conversion is successful (i.e., the string contains a valid number), it returns the `Float` value. If the string is empty or contains non-numeric characters, it returns `null`. This prevents app crashes due to invalid user input.
*   The `height` variable is handled similarly.

### Step 3: BMI Formula and Category Logic

Inside the `calculateBMI` method, we'll implement the core calculation and categorize the BMI.

```kotlin
// ... inside calculateBMI() function ...

// Check if both weight and height have valid (non-null) values
if (weight != null && height != null) {
    // Convert height from centimeters to meters for the formula
    val heightInMeters = height / 100

    // Calculate BMI: weight / (height_in_meters)^2
    // kotlin.math.pow is used for exponentiation
    val bmi = weight / heightInMeters.pow(2)

    // Format BMI to two decimal places
    val bmiResult = String.format("%.2f", bmi)

    // Determine BMI category using a 'when' expression
    val bmiCategory = when {
        bmi < 18.5 -> "Underweight"
        bmi < 25 -> "Normal weight"
        bmi < 30 -> "Overweight"
        else -> "Obese"
    }

    // This is where we will display the result (Step 4)
    // For now, let's add a placeholder to know we reached here
    binding.resultText.text = "BMI: $bmiResult\nCategory: $bmiCategory"

} else {
    // If either weight or height is null (invalid input)
    binding.resultText.text = "Invalid Input"
}
```

*   `if (weight != null && height != null)`: This condition ensures that the calculation only proceeds if both `weight` and `height` inputs are valid numbers. Otherwise, "Invalid Input" is displayed.
*   `val heightInMeters = height / 100`: The standard BMI formula requires height in meters, so we convert centimeters to meters.
*   `val bmi = weight / heightInMeters.pow(2)`: This is the BMI formula: `weight` divided by the square of `heightInMeters`. `kotlin.math.pow(2)` is used to calculate the square.
*   `val bmiResult = String.format("%.2f", bmi)`: This formats the `bmi` value to two decimal places. `%.2f` is a format specifier for a floating-point number with exactly two digits after the decimal point.
*   `val bmiCategory = when { ... }`: The `when` expression (similar to `switch` in other languages) is used to categorize the BMI based on standard health ranges:
    *   Less than 18.5: Underweight
    *   18.5 to less than 25: Normal weight
    *   25 to less than 30: Overweight
    *   30 or greater: Obese
    *(These categories are based on common BMI charts; minor variations may exist.)*

### Step 4: Setting Output on Result Text View

This step is already included in the previous section's code block for `calculateBMI`. It sets the calculated `bmiResult` and `bmiCategory` to the `resultText` `TextView`.

```kotlin
// ... inside the 'if (weight != null && height != null)' block ...

binding.resultText.text = "BMI: $bmiResult\nCategory: $bmiCategory"
```

*   `$bmiResult` and `$bmiCategory`: These use Kotlin's string templates to embed the variable values directly into the string.
*   `\n`: This inserts a new line, making the output more readable.

### Step 5: Calling `calculateBMI` on Button Click

Finally, we need to connect our "Calculate BMI" button to the `calculateBMI()` function. This is done within the `onCreate` method using an `setOnClickListener`.

```kotlin
// ... inside onCreate() after setContentView(binding.root) ...

// Set an OnClickListener for the calculate button
binding.calculateBtn.setOnClickListener {
    calculateBMI() // Call our BMI calculation method when the button is clicked
}
```

Now, when the user taps `calculateBtn`, the `calculateBMI()` function will execute, processing inputs and displaying the result.

## Running the Application

It's time to run your application and test it!

1.  Click the "Run App" button (green play icon) in Android Studio.
2.  Choose your emulator or connected device.
3.  Once the app launches:
    *   Enter a weight (e.g., 60) and a height (e.g., 160).
    *   Tap the "Calculate BMI" button.
    *   Observe the result displayed below the button (e.g., "BMI: 23.44\nCategory: Normal weight").
    *   Try different values, including invalid ones (e.g., empty height, non-numeric input) to see the "Invalid Input" message.

If everything is correctly implemented, your BMI calculator should function as expected!

## Conclusion

Congratulations! You've successfully built your first Android application – a BMI calculator. In this project, you applied fundamental Android development concepts:

*   **Project Setup:** Creating a new Android Studio project.
*   **UI Design:** Laying out the user interface using `LinearLayout`, `CardView`, `TextView`, `EditText`, and `Button` in XML.
*   **View Binding:** Efficiently accessing UI elements from Kotlin code without `findViewById`.
*   **User Input Handling:** Retrieving text from `EditText` fields.
*   **Type Conversion and Null Safety:** Using `toFloatOrNull()` to safely convert strings to numbers and handle invalid inputs.
*   **Kotlin Logic:** Implementing mathematical calculations (`pow()`), string formatting (`String.format()`), and conditional logic (`when` expression).
*   **Event Handling:** Responding to user interactions (button clicks) with `setOnClickListener`.

This project serves as a solid foundation. Stay tuned for more beginner-friendly projects that will further enhance your Android development skills!