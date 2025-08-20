# ViewModel in Android Studio using Kotlin ｜ Android Knowledge

Welcome! In this chapter, we will delve into one of the core components of the MVVM (Model-View-ViewModel) architecture: the ViewModel. We'll explore its purpose, how it fits within the MVVM pattern, and demonstrate its practical implementation by building a simple counter application in Android Studio using Kotlin.

## Understanding MVVM Architecture

In simple terms, MVVM architecture provides a well-organized structure for your project. It achieves this by separating concerns into three distinct components:

*   **Model:** Represents the data layer. This could be local data sources like Room or SQLite databases, or remote data sources such as REST APIs accessed via Retrofit. The Model's sole responsibility is to provide and manage data.
*   **View:** Handles the user interface (UI). This includes all visual components, designs, XML layouts, and user interactions. The View's responsibility is purely to display data and capture user input.
*   **ViewModel:** Acts as a bridge or mediator between the View and the Model. It is responsible for preparing and managing data for the UI, handling UI-related logic, and surviving configuration changes. It facilitates communication between the View and the Model, ensuring they remain decoupled.

While the Model provides the data and the View displays it, the question often arises: *how do the UI and data communicate with each other effectively and efficiently?* This is precisely where the ViewModel comes into play.

## What is ViewModel?

As established, the ViewModel serves as a crucial intermediary between the View and the Model. Its primary responsibilities include:

*   **Data Preparation and Management:** It transforms data from the Model into a format that the View can easily display.
*   **Communication Hub:** It facilitates communication between the View and the Model, handling requests such as reading, writing, updating, or deleting data.
*   **UI-related Logic:** It contains the business logic that prepares data for the UI, but it never directly references the View to avoid memory leaks.
*   **Lifecycle Awareness:** One of its most significant advantages is its ability to survive configuration changes (e.g., screen rotations), ensuring that UI-related data is not lost.

Consider a simple example, like a **Notes App**:

*   **Model:** The notes database (e.g., SQLite or Room) represents the data source.
*   **View:** A `RecyclerView` or `ListView` that displays the list of notes, along with individual note display screens, represents the UI.
*   **ViewModel:** This component acts as the mediator. It would contain logic to fetch notes from the database (Model) and prepare them for display in the `RecyclerView` (View). When a user wants to add, edit, or delete a note, the View communicates this request to the ViewModel, which then interacts with the Model to perform the necessary data operations.

This clear separation of concerns makes the application more maintainable, testable, and robust.

## Practical Implementation: Building a Counter App with ViewModel

To understand ViewModel in detail, let's create a simple counter application. When the user clicks a button, a counter value will increment.

### Project Setup and Prerequisites

1.  Open Android Studio and choose "Empty Views Activity" for a new project.
2.  Name the project `LearnViewModel`.

Before diving into the core logic, let's set up the necessary prerequisites:

*   **`colors.xml`**: Add a custom color.
    ```xml
    <!-- res/values/colors.xml -->
    <?xml version="1.0" encoding="utf-8"?>
    <resources>
        <!-- Existing colors -->
        <color name="red">#FF3131</color>
    </resources>
    ```
*   **`themes.xml`**: Add theme attributes for a more consistent look.
    ```xml
    <!-- res/values/themes.xml -->
    <resources xmlns:tools="http://schemas.android.com/tools">
        <!-- Base application theme. -->
        <style name="Theme.LearnViewModel" parent="Theme.MaterialComponents.DayNight.DarkActionBar">
            <!-- Primary brand color. -->
            <item name="colorPrimary">@color/purple_500</item>
            <item name="colorPrimaryVariant">@color/purple_700</item>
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
*   **`build.gradle (Module: app)`**:
    1.  Enable View Binding.
    2.  Add the ViewModel dependency.
    3.  Click "Sync Now" after making changes.

    ```gradle
    // build.gradle (Module: app)
    plugins {
        id 'com.android.application'
        id 'org.jetbrains.kotlin.android'
    }

    android {
        namespace 'com.example.learnviewmodel'
        compileSdk 34

        defaultConfig {
            applicationId "com.example.learnviewmodel"
            minSdk 24
            targetSdk 34
            versionCode 1
            versionName "1.0"

            testInstrumentationRunner "androidx.test.runner.AndroidJUnitRunner"
        }

        buildTypes {
            release {
                minifyEnabled false
                proguardFiles getDefaultProguardFile('proguard-android-optimize.txt'), 'proguard-rules.pro'
            }
        }
        compileOptions {
            sourceCompatibility JavaVersion.VERSION_1_8
            targetCompatibility JavaVersion.VERSION_1_8
        }
        kotlinOptions {
            jvmTarget = '1.8'
        }

        // Enable View Binding
        buildFeatures {
            viewBinding = true
        }
    }

    dependencies {
        // Existing dependencies
        implementation 'androidx.core:core-ktx:1.9.0'
        implementation 'androidx.appcompat:appcompat:1.6.1'
        implementation 'com.google.android.material:material:1.11.0'
        implementation 'androidx.constraintlayout:constraintlayout:2.1.4'
        testImplementation 'junit:junit:4.13.2'
        androidTestImplementation 'androidx.test.ext:junit:1.1.5'
        androidTestImplementation 'androidx.test.espresso:espresso-core:3.5.1'

        // ViewModel Dependencies
        // ViewModel itself
        implementation 'androidx.lifecycle:lifecycle-viewmodel-ktx:2.6.2'
        // LiveData
        implementation 'androidx.lifecycle:lifecycle-livedata-ktx:2.6.2'
    }
    ```
    *Note: You may also add a background variable in your styles or directly in your layout for better presentation, though it's optional for this tutorial.*

### Designing the User Interface (View)

Now, let's create the layout for our simple counter app in `activity_main.xml`. This will serve as our **View**.

```xml
<!-- activity_main.xml -->
<?xml version="1.0" encoding="utf-8"?>
<androidx.constraintlayout.widget.ConstraintLayout xmlns:android="http://schemas.android.com/apk/res/android"
    xmlns:app="http://schemas.android.com/apk/res-auto"
    xmlns:tools="http://schemas.android.com/tools"
    android:layout_width="match_parent"
    android:layout_height="match_parent"
    tools:context=".MainActivity">

    <TextView
        android:id="@+id/textViewCounter"
        android:layout_width="wrap_content"
        android:layout_height="wrap_content"
        android:text="0"
        android:textSize="48sp"
        android:textStyle="bold"
        app:layout_constraintBottom_toTopOf="@+id/buttonIncrement"
        app:layout_constraintEnd_toEndOf="parent"
        app:layout_constraintHorizontal_bias="0.5"
        app:layout_constraintStart_toStartOf="parent"
        app:layout_constraintTop_toTopOf="parent"
        app:layout_constraintVertical_chainStyle="packed" />

    <Button
        android:id="@+id/buttonIncrement"
        android:layout_width="wrap_content"
        android:layout_height="wrap_content"
        android:text="Increment"
        android:textSize="24sp"
        android:padding="16dp"
        android:layout_marginTop="32dp"
        app:layout_constraintBottom_toBottomOf="parent"
        app:layout_constraintEnd_toEndOf="parent"
        app:layout_constraintHorizontal_bias="0.5"
        app:layout_constraintStart_toStartOf="parent"
        app:layout_constraintTop_toBottomOf="@+id/textViewCounter" />

</androidx.constraintlayout.widget.ConstraintLayout>
```
In this layout, `textViewCounter` and `buttonIncrement` are our UI components, representing the **View** layer.

### Creating the ViewModel Class

Next, we will create our `ViewModel` class, which will manage the counter data and provide operations to interact with it.

1.  Right-click on your package (`com.example.learnviewmodel`), select "New" > "Kotlin Class/File", and name it `MyViewModel`.
2.  Make `MyViewModel` extend `androidx.lifecycle.ViewModel`.

Within `MyViewModel`, we define our "data" for this simple project: a `counter` variable.

```kotlin
// MyViewModel.kt
package com.example.learnviewmodel

import androidx.lifecycle.ViewModel

class MyViewModel : ViewModel() {

    // Our "data" or "Model" for this simple app
    private var counter: Int = 0

    /**
     * Reads and returns the current value of the counter.
     */
    fun getInitialCounter(): Int {
        return counter
    }

    /**
     * Increments the counter and returns its new value.
     */
    fun getUpdatedCounter(): Int {
        // Using pre-increment (++) ensures the value is incremented *before* being returned.
        // If we used counter++, the current value would be returned, then incremented for the next call.
        return ++counter
    }
}
```

#### Understanding `++counter` vs `counter++`

*   **`++counter` (Pre-increment):** Increments the value of `counter` *first*, then uses the new incremented value.
    *   Example: If `counter` is 0, `++counter` makes `counter` 1, and the expression evaluates to 1.
*   **`counter++` (Post-increment):** Uses the current value of `counter` *first*, then increments `counter` for subsequent use.
    *   Example: If `counter` is 0, `counter++` evaluates to 0, and *then* `counter` becomes 1.

For our counter app, we want the `TextView` to immediately reflect the incremented value, so `++counter` is the correct choice.

### Connecting View and ViewModel in MainActivity

Now that we have our View (`activity_main.xml`) and ViewModel (`MyViewModel.kt`) ready, let's connect them in our `MainActivity.kt`.

1.  First, set up View Binding in `MainActivity`.
2.  Declare and initialize an instance of `MyViewModel` using `ViewModelProvider`.
3.  Set the initial counter value from `MyViewModel` to the `textViewCounter`.
4.  Implement an `OnClickListener` for the `buttonIncrement` to update the counter via `MyViewModel`.

```kotlin
// MainActivity.kt
package com.example.learnviewmodel

import androidx.appcompat.app.AppCompatActivity
import android.os.Bundle
import androidx.lifecycle.ViewModelProvider // Import ViewModelProvider
import com.example.learnviewmodel.databinding.ActivityMainBinding // Import your binding class

class MainActivity : AppCompatActivity() {

    private lateinit var binding: ActivityMainBinding
    private lateinit var myViewModel: MyViewModel // Declare ViewModel instance

    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        binding = ActivityMainBinding.inflate(layoutInflater)
        setContentView(binding.root)

        // Initialize MyViewModel using ViewModelProvider
        // ViewModelProvider manages the lifecycle of the ViewModel.
        // 'this' (the Activity) is the ViewModelStoreOwner.
        myViewModel = ViewModelProvider(this).get(MyViewModel::class.java)

        // Set the initial counter value from ViewModel to the TextView
        // We call getInitialCounter() from our ViewModel.
        // .toString() is needed because setText expects a String.
        binding.textViewCounter.text = myViewModel.getInitialCounter().toString()

        // Set OnClickListener for the increment button
        binding.buttonIncrement.setOnClickListener {
            // When the button is clicked, update the counter via ViewModel
            // and display the new value.
            binding.textViewCounter.text = myViewModel.getUpdatedCounter().toString()
        }
    }
}
```

### Running and Testing the App

Run the application on an emulator or a physical device.

1.  Initially, the `TextView` will display `0`.
2.  Click the "Increment" button.
3.  Observe that the count increments by `1` with each click (0, 1, 2, 3, and so on).

The app functions as expected, but you might wonder: "Why go through all this trouble? Couldn't I just declare `counter = 0` directly in `MainActivity` and increment it there?" This leads us to the most significant advantage of using ViewModel.

## Why Use ViewModel?

While the counter app might seem simple enough to implement without ViewModel, using it provides two critical benefits for real-world Android applications:

### 1. Structured and Organized Code

ViewModel enforces a clean separation of concerns within your application.

*   **View:** Deals solely with UI elements and user interactions.
*   **Model:** Manages data storage and retrieval.
*   **ViewModel:** Handles UI logic and acts as an intermediary, processing data for the UI and handling requests from the UI.

If you were to put all the counter logic (data, UI updates, etc.) directly into `MainActivity`, a complex app would quickly become chaotic and hard to manage. ViewModel promotes a more organized, maintainable, and testable codebase by adhering to the MVVM pattern.

### 2. Handling System Configuration Changes

This is the most crucial reason for using ViewModel. Android Activities are often destroyed and recreated during system configuration changes, such as screen rotations, language changes, or keyboard availability changes. Without ViewModel, any transient UI state or data held within the Activity would be lost.

Let's illustrate this with an example:

**Scenario without ViewModel:**
Imagine you have a counter implemented directly within an Activity (e.g., `counter` variable in `MainActivity` without `MyViewModel`).

1.  You run the app and increment the count to `5`.
2.  You rotate the device screen.
3.  The Activity is destroyed and recreated. The `counter` variable resets to its initial value, which is `0`.

This behavior is extremely annoying for users, as their progress is lost with every rotation.

**Scenario with ViewModel:**
Now, consider our counter app built with `MyViewModel`.

1.  You run the app and increment the count to `5`.
2.  You rotate the device screen.
3.  The Activity is destroyed and recreated, but the **ViewModel survives** this configuration change.
4.  When the new Activity instance is created, it requests the same `MyViewModel` instance (because `ViewModelProvider` intelligently retrieves the existing one).
5.  The `MyViewModel` instance still holds the `counter` value as `5`.
6.  The `TextView` is updated with `5`, and the count persists!

This ability of ViewModel to persist UI-related data across configuration changes is invaluable, preventing data loss and providing a seamless user experience.

## Conclusion

The ViewModel is an essential component in modern Android development, particularly when adhering to the MVVM architecture. It not only helps in organizing your code into a clean, maintainable structure but also elegantly solves the common problem of data persistence across system configuration changes. By acting as a lifecycle-aware bridge between your UI and data layers, ViewModel empowers you to build more robust, user-friendly, and scalable Android applications.