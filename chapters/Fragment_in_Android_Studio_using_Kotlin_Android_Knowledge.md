# Fragment in Android Studio using Kotlin ｜ Android Knowledge

This chapter delves into the fundamentals of Fragments in Android, a crucial component for building flexible and modular user interfaces. We'll explore what Fragments are, how they differ from Activities, and walk through a practical example of implementing them using `FragmentTransaction` and `FragmentContainerView`.

## Understanding Fragments

Before diving into implementation, it's essential to grasp the core concepts of Android Fragments.

### What is a Fragment?

A `Fragment` represents a behavior or a portion of user interface in an `Activity`. You can combine multiple fragments in a single activity to build a multi-pane UI and reuse a fragment in multiple activities. Think of an `Activity` as a full screen, and a `Fragment` as a modular, reusable part of that screen.

### Fragment vs. Activity

The primary distinction between a `Fragment` and an `Activity` lies in their scope and purpose:

*   **Activity:** Represents a single, full screen of your application. It acts as the primary container for your UI.
*   **Fragment:** Represents a portion of a UI on the screen. Multiple fragments can coexist within a single `Activity`, allowing for more dynamic and adaptable layouts.

Furthermore, a Fragment has its own lifecycle, which is closely tied to the lifecycle of its host Activity.

### Practical Use Cases

Fragments are indispensable for creating adaptive and dynamic user experiences. A common real-world example is the implementation of **Bottom Navigation** or **Navigation Drawers**. In such scenarios:

*   The main Activity and its navigation elements (like the bottom bar or drawer) remain static.
*   Only the `FragmentContainerView` within the Activity is replaced, displaying different content (Fragments) based on user interaction, while the surrounding UI remains consistent. This provides a seamless user experience without redrawing the entire screen.

## Project Goal and Approach

In this chapter, we will build a simple Android application with two buttons. Clicking the first button will display "Fragment One," and clicking the second button will display "Fragment Two." This project aims to demonstrate the fundamental mechanics of fragment transactions.

While there are multiple ways to manage fragments (e.g., Navigation Component, FrameLayout), we will focus on a common and foundational approach: **using `FragmentTransaction` with `FragmentContainerView`**. This method provides explicit control over fragment operations.

## Project Setup

Let's begin by setting up a new Android Studio project.

### Creating the Project

1.  Open Android Studio.
2.  Select **"New Project"**.
3.  Choose the **"Empty Views Activity"** template.
4.  Click **"Next"**.
5.  Configure your project:
    *   **Name:** `LearnFragment`
    *   **Package name:** (default is fine, e.g., `com.example.learnfragment`)
    *   **Save location:** (choose your preferred path)
    *   **Language:** Kotlin
    *   **Minimum SDK:** (choose as per your requirements, API 21+ is common)
6.  Click **"Finish"**.

### Prerequisites: Customizing Colors and Themes

To make our UI visually distinct, we'll add custom colors and apply them to our app's theme.

#### `colors.xml`

Navigate to `app/src/main/res/values/colors.xml` and add the following color definitions:

```xml
<?xml version="1.0" encoding="utf-8"?>
<resources>
    <color name="purple_200">#FFBB86FC</color>
    <color name="purple_500">#FF6200EE</color>
    <color name="purple_700">#FF3700B3</color>
    <color name="teal_200">#FF03DAC5</color>
    <color name="teal_700">#FF018786</color>
    <color name="black">#FF000000</color>
    <color name="white">#FFFFFFFF</color>

    <!-- Custom Colors -->
    <color name="blue">#1A90F1</color>
    <color name="yellow">#FFD230</color>
</resources>
```

#### `themes.xml`

Now, open `app/src/main/res/values/themes.xml` (and `themes.xml (night)` for dark mode, if desired) and modify the `Theme.LearnFragment` style to use our new blue color:

```xml
<resources xmlns:tools="http://schemas.android.com/tools">
    <!-- Base application theme. -->
    <style name="Theme.LearnFragment" parent="Theme.MaterialComponents.DayNight.DarkActionBar">
        <!-- Primary brand color. -->
        <item name="colorPrimary">@color/blue</item>
        <item name="colorPrimaryVariant">@color/blue</item>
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

### Prerequisites: Enabling View Binding

View Binding is a feature that allows you to more easily write code that interacts with views. It replaces `findViewById()` by generating a binding class for each XML layout file, providing direct references to views.

Open your `app/build.gradle` (Module: `LearnFragment.app`) file and add the following inside the `android { ... }` block:

```gradle
android {
    ...
    buildFeatures {
        viewBinding true
    }
    ...
}
```

After adding this, **sync your project** with Gradle files by clicking "Sync Now" in the notification bar that appears. With View Binding enabled, you will no longer need to use `findViewById()` to reference UI elements. Instead, you'll access them directly through the generated binding object.

## Designing the Layout (`activity_main.xml`)

Our main activity's layout will consist of a `FragmentContainerView` to host our fragments and two buttons to trigger fragment transitions.

Open `app/src/main/res/layout/activity_main.xml`. Replace its content with the following:

```xml
<?xml version="1.0" encoding="utf-8"?>
<androidx.constraintlayout.widget.ConstraintLayout xmlns:android="http://schemas.android.com/apk/res/android"
    xmlns:app="http://schemas.android.com/apk/res-auto"
    xmlns:tools="http://schemas.android.com/tools"
    android:layout_width="match_parent"
    android:layout_height="match_parent"
    android:padding="16dp"
    tools:context=".MainActivity">

    <!-- Fragment Container View -->
    <androidx.fragment.app.FragmentContainerView
        android:id="@+id/fragment_container"
        android:layout_width="0dp"
        android:layout_height="0dp"
        app:layout_constraintTop_toTopOf="parent"
        app:layout_constraintBottom_toTopOf="@id/button_fragment_one"
        app:layout_constraintStart_toStartOf="parent"
        app:layout_constraintEnd_toEndOf="parent"
        android:layout_marginBottom="16dp" />

    <!-- Button for Fragment One -->
    <Button
        android:id="@+id/button_fragment_one"
        android:layout_width="0dp"
        android:layout_height="wrap_content"
        android:text="Go to Fragment One"
        app:layout_constraintBottom_toTopOf="@id/button_fragment_two"
        app:layout_constraintStart_toStartOf="parent"
        app:layout_constraintEnd_toEndOf="parent"
        android:layout_marginBottom="8dp" />

    <!-- Button for Fragment Two -->
    <Button
        android:id="@+id/button_fragment_two"
        android:layout_width="0dp"
        android:layout_height="wrap_content"
        android:text="Go to Fragment Two"
        app:layout_constraintBottom_toBottomOf="parent"
        app:layout_constraintStart_toStartOf="parent"
        app:layout_constraintEnd_toEndOf="parent" />

</androidx.constraintlayout.widget.ConstraintLayout>
```

Here's a breakdown of the layout:

*   **`FragmentContainerView`**: This is the modern and recommended way to embed fragments in an activity's layout. We give it an `id` of `fragment_container`. Its `layout_width` and `layout_height` are set to `0dp` because it will occupy space defined by its constraints, stretching from the top of the parent to just above `button_fragment_one`.
*   **Buttons**: Two `Button` elements are placed at the bottom, constrained to each other and the parent, allowing users to switch between fragments.

## Creating Fragments

Next, we need to create the actual fragment classes that will be displayed within our `FragmentContainerView`.

### Creating `FragmentOne` and `FragmentTwo`

1.  In the Android Studio Project panel, right-click on your package name (e.g., `com.example.learnfragment`).
2.  Select **"New" > "Fragment" > "Fragment (Blank)"**.
3.  For the first fragment:
    *   **Fragment Name:** `FragmentOne`
    *   Ensure "Create layout XML?" and "Include fragment factory methods?" are checked.
4.  Click **"Finish"**.

Repeat the same steps to create `FragmentTwo`:

1.  Right-click on your package name.
2.  Select **"New" > "Fragment" > "Fragment (Blank)"**.
3.  For the second fragment:
    *   **Fragment Name:** `FragmentTwo`
4.  Click **"Finish"**.

Android Studio will generate `FragmentOne.kt`, `fragment_one.xml`, `FragmentTwo.kt`, and `fragment_two.xml`.

### Cleaning Up Fragment Code

For this basic example, our fragments won't perform complex operations. We will simplify their Kotlin files by removing boilerplate code, leaving only the essential `onCreateView` method. This method is crucial because it's where your fragment's UI is inflated and returned.

#### `FragmentOne.kt`

Open `app/src/main/java/com/example/learnfragment/FragmentOne.kt` and modify it as follows:

```kotlin
package com.example.learnfragment

import android.os.Bundle
import androidx.fragment.app.Fragment
import android.view.LayoutInflater
import android.view.View
import android.view.ViewGroup
import com.example.learnfragment.databinding.FragmentOneBinding // Corrected import

class FragmentOne : Fragment() {

    // Using View Binding for the fragment's layout
    private var _binding: FragmentOneBinding? = null
    private val binding get() = _binding!!

    override fun onCreateView(
        inflater: LayoutInflater, container: ViewGroup?,
        savedInstanceState: Bundle?
    ): View? {
        // Inflate the layout for this fragment using View Binding
        _binding = FragmentOneBinding.inflate(inflater, container, false)
        return binding.root
    }

    override fun onDestroyView() {
        super.onDestroyView()
        _binding = null // Clear binding when view is destroyed
    }
}
```

Similarly, modify `FragmentTwo.kt`:

#### `FragmentTwo.kt`

```kotlin
package com.example.learnfragment

import android.os.Bundle
import androidx.fragment.app.Fragment
import android.view.LayoutInflater
import android.view.View
import android.view.ViewGroup
import com.example.learnfragment.databinding.FragmentTwoBinding // Corrected import

class FragmentTwo : Fragment() {

    // Using View Binding for the fragment's layout
    private var _binding: FragmentTwoBinding? = null
    private val binding get() = _binding!!

    override fun onCreateView(
        inflater: LayoutInflater, container: ViewGroup?,
        savedInstanceState: Bundle?
    ): View? {
        // Inflate the layout for this fragment using View Binding
        _binding = FragmentTwoBinding.inflate(inflater, container, false)
        return binding.root
    }

    override fun onDestroyView() {
        super.onDestroyView()
        _binding = null // Clear binding when view is destroyed
    }
}
```

You can also make a small visual change to `fragment_one.xml` and `fragment_two.xml` to easily distinguish them. For instance, change the `TextView` text and background color.

#### `fragment_one.xml`

```xml
<?xml version="1.0" encoding="utf-8"?>
<FrameLayout xmlns:android="http://schemas.android.com/apk/res/android"
    xmlns:tools="http://schemas.android.com/tools"
    android:layout_width="match_parent"
    android:layout_height="match_parent"
    android:background="@color/yellow"
    tools:context=".FragmentOne">

    <TextView
        android:layout_width="wrap_content"
        android:layout_height="wrap_content"
        android:text="This is Fragment One"
        android:textSize="24sp"
        android:textStyle="bold"
        android:layout_gravity="center"
        android:textColor="@color/black" />

</FrameLayout>
```

#### `fragment_two.xml`

```xml
<?xml version="1.0" encoding="utf-8"?>
<FrameLayout xmlns:android="http://schemas.android.com/apk/res/android"
    xmlns:tools="http://schemas.android.com/tools"
    android:layout_width="match_parent"
    android:layout_height="match_parent"
    android:background="@color/blue"
    tools:context=".FragmentTwo">

    <TextView
        android:layout_width="wrap_content"
        android:layout_height="wrap_content"
        android:text="This is Fragment Two"
        android:textSize="24sp"
        android:textStyle="bold"
        android:layout_gravity="center"
        android:textColor="@color/white" />

</FrameLayout>
```

## Implementing Fragment Logic (`MainActivity.kt`)

Now, let's connect our fragments to the buttons in `MainActivity`. We'll break down the process into four clear steps.

Open `app/src/main/java/com/example/learnfragment/MainActivity.kt`.

### Step 1: Declare Variables

First, we'll declare the necessary variables that will be used throughout our `MainActivity`.

```kotlin
package com.example.learnfragment

import androidx.appcompat.app.AppCompatActivity
import android.os.Bundle
import androidx.fragment.app.Fragment
import androidx.fragment.app.FragmentManager // Import FragmentManager
import com.example.learnfragment.databinding.ActivityMainBinding // Import View Binding class

class MainActivity : AppCompatActivity() {

    // Declare FragmentManager and View Binding instance
    private lateinit var fragmentManager: FragmentManager
    private lateinit var binding: ActivityMainBinding

    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        // Remaining steps will go here
    }
}
```

*   **`fragmentManager`**: An instance of `FragmentManager` is crucial for performing `FragmentTransaction` operations like adding, removing, or replacing fragments within an activity.
*   **`binding`**: This variable will hold the generated View Binding class for `activity_main.xml`. Note that its name (`ActivityMainBinding`) directly corresponds to your layout file name (`activity_main.xml`). If your activity were `LoginActivity`, the binding class would be `ActivityLoginBinding`. This naming convention is vital.

### Step 2: Set Root Binding

In the `onCreate` method, initialize the `binding` object and set the activity's content view using the root of the binding.

```kotlin
// Inside MainActivity.kt, within the onCreate method
override fun onCreate(savedInstanceState: Bundle?) {
    super.onCreate(savedInstanceState)
    // Initialize binding
    binding = ActivityMainBinding.inflate(layoutInflater)
    // Set the content view to the root of the binding
    setContentView(binding.root)

    // Initialize fragmentManager
    fragmentManager = supportFragmentManager

    // Remaining steps will follow
}
```

*   `ActivityMainBinding.inflate(layoutInflater)`: This line inflates the layout XML file (`activity_main.xml`) and returns an instance of the `ActivityMainBinding` class, which contains references to all views in your layout.
*   `setContentView(binding.root)`: This sets the root view of the inflated layout as the content view for the activity. The `binding.root` represents the top-level layout in `activity_main.xml`, which is our `ConstraintLayout`.

### Step 3: Create `goToFragment` Method

Now, we'll create a dedicated method to handle fragment transitions. This method will encapsulate the logic for replacing one fragment with another.

```kotlin
// Inside MainActivity.kt, outside onCreate but within the MainActivity class
private fun goToFragment(fragment: Fragment) {
    // Begin a fragment transaction
    fragmentManager.beginTransaction().apply {
        // Replace the existing fragment in the container with the new fragment
        replace(R.id.fragment_container, fragment)
        // Commit the transaction to apply the changes
        commit()
    }
}
```

Let's break down the `goToFragment` method:

*   **`fragmentManager.beginTransaction()`**: This initiates a series of fragment operations (like add, remove, or replace). A "transaction" refers to a set of changes that are applied together.
*   **`.apply { ... }`**: This is a Kotlin scope function that allows you to configure the `FragmentTransaction` object.
*   **`replace(R.id.fragment_container, fragment)`**: This is the core operation.
    *   `R.id.fragment_container`: Specifies the ID of the `FragmentContainerView` in `activity_main.xml` where the fragment will be placed.
    *   `fragment`: This is the new `Fragment` instance (e.g., `FragmentOne()` or `FragmentTwo()`) that will replace any existing fragment in the specified container.
*   **`commit()`**: This method finalizes and applies all changes made within the transaction. Until `commit()` is called, the changes are staged but not yet visible.

### Step 4: Attach to Button Click Listeners

Finally, we'll connect our `goToFragment` method to the click listeners of our buttons. This will trigger the fragment transitions when the user taps on a button.

```kotlin
// Inside MainActivity.kt, within the onCreate method, after initializing fragmentManager
override fun onCreate(savedInstanceState: Bundle?) {
    super.onCreate(savedInstanceState)
    binding = ActivityMainBinding.inflate(layoutInflater)
    setContentView(binding.root)

    fragmentManager = supportFragmentManager

    // Set click listener for Fragment One button
    binding.buttonFragmentOne.setOnClickListener {
        goToFragment(FragmentOne()) // Navigate to FragmentOne
    }

    // Set click listener for Fragment Two button
    binding.buttonFragmentTwo.setOnClickListener {
        goToFragment(FragmentTwo()) // Navigate to FragmentTwo
    }
}
```

*   `binding.buttonFragmentOne`: Thanks to View Binding, we can directly access our button by its ID (`button_fragment_one`) from the `binding` object. No `findViewById()` needed!
*   `setOnClickListener { ... }`: This sets up a listener that executes the provided lambda expression when the button is clicked.
*   `goToFragment(FragmentOne())` / `goToFragment(FragmentTwo())`: Inside the listener, we call our `goToFragment` method, passing a new instance of the desired fragment.

## Running the Application

Now, run your application on an emulator or a physical device.

1.  Initially, your `MainActivity` layout will be displayed, showing the two buttons and an empty space above them (where the `FragmentContainerView` is). You could optionally load an initial fragment here if desired.
2.  Click the **"Go to Fragment One"** button. You should see "This is Fragment One" appear in the yellow background, replacing the empty container. Notice that the buttons remain at the bottom, unaffected.
3.  Click the **"Go to Fragment Two"** button. "This is Fragment Two" will appear in the blue background, replacing Fragment One. Again, the buttons stay in place.

This demonstrates how fragments allow you to dynamically swap out portions of your UI while keeping other parts of the Activity's layout static.

## Conclusion

Fragments are a powerful tool in Android development for creating flexible, reusable, and modular UIs. By understanding their relationship with Activities and mastering `FragmentTransaction` operations, you can build adaptive layouts that cater to different screen sizes and provide a smooth user experience. This fundamental understanding is crucial for progressing to more advanced topics like the Navigation Component, which builds upon these core concepts.