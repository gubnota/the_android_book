# Bottom Navigation in Android Studio using Kotlin ｜ Android Knowledge

## Introduction to Bottom Navigation

This chapter guides you through creating a simple, yet effective, bottom navigation bar in Android applications using Kotlin. Unlike a complex, feature-rich implementation, this approach focuses on fundamental concepts, making it accessible for beginners. The core logic of bottom navigation is similar to a navigation drawer, relying on menus and fragments to manage different sections of an application. While Android Studio provides a pre-defined template for bottom navigation, this guide demonstrates how to build it from scratch for a deeper understanding.

To begin, we will use an **Empty Views Activity** in Android Studio.

## Project Setup and Prerequisites

### Project Creation

1.  Launch Android Studio.
2.  Select **Empty Views Activity**.
3.  Name the project: `BottomNavigation`.
4.  Click **Finish**.

### Customizing Colors (`colors.xml`)

Open `app/res/values/colors.xml` and add the following custom color definitions:

```xml
<color name="blue">#1A90F1</color>
<color name="yellow">#FFD230</color>
```

### Customizing Theme (`themes.xml`)

Navigate to `app/res/values/themes.xml`. Modify the `Theme.BottomNavigation` style to utilize the newly defined colors for a consistent look. Specifically, set the `colorPrimary` and `colorPrimaryVariant`.

```xml
<style name="Theme.BottomNavigation" parent="Theme.Material3.DayNight.NoActionBar">
    <!-- Primary brand color. -->
    <item name="colorPrimary">@color/blue</item>
    <item name="colorPrimaryVariant">@color/blue</item>
    <item name="android:statusBarColor">@color/blue</item>
    <!-- Customize your theme here. -->
</style>
```

### Customizing Active Indicator Style

For Android Studio versions like Flamingo and later, Material Design 3 introduces an "active indicator" for `BottomNavigationView` items, which by default is gray. To customize this indicator to `yellow` when a bottom navigation item is selected, define a new style in `themes.xml` (or a dedicated `styles.xml` file):

```xml
<style name="itemActiveIndicatorStyle" parent="Widget.Material3.BottomNavigationView.ActiveIndicator">
    <item name="android:color">@color/yellow</item>
</style>
```

### Adding Vector Assets

Bottom navigation items typically require icons. We will add five vector assets for our navigation.

To add a vector asset:
1.  Right-click on the `res` folder in your project.
2.  Select **New > Vector Asset**.
3.  Click on "Clip Art" to search for icons.
4.  Search for and add the following icons (common names for the assets):
    *   `home`
    *   `search`
    *   `add` (or `plus`)
    *   `star` (can be used for "Dreams")
    *   `person` (or `account_circle` for "Profile")

Repeat this process for all five icons.

## Creating the Bottom Menu (`bottom_menu.xml`)

Similar to a navigation drawer, a bottom navigation bar uses a menu resource to define its items.

1.  Right-click on the `res` folder.
2.  Select **New > Android Resource Directory**.
3.  For "Resource type," choose `menu`.
4.  Click **OK**.
5.  Right-click on the newly created `menu` folder.
6.  Select **New > Menu Resource File**.
7.  Name the file: `bottom_menu`.
8.  Click **OK**.

Now, open `res/menu/bottom_menu.xml` and define five menu items, reminiscent of an Instagram-like bottom navigation layout:

```xml
<?xml version="1.0" encoding="utf-8"?>
<menu xmlns:android="http://schemas.android.com/apk/res/android">

    <item
        android:id="@+id/bottom_home"
        android:icon="@drawable/ic_home"
        android:title="Home" />

    <item
        android:id="@+id/bottom_search"
        android:icon="@drawable/ic_search"
        android:title="Search" />

    <item
        android:id="@+id/bottom_add"
        android:icon="@drawable/ic_add"
        android:title="Add" />

    <item
        android:id="@+id/bottom_dreams"
        android:icon="@drawable/ic_star"
        android:title="Dreams" />

    <item
        android:id="@+id/bottom_profile"
        android:icon="@drawable/ic_person"
        android:title="Profile" />
</menu>
```

Make sure to replace `ic_home`, `ic_search`, etc., with the actual drawable names of the vector assets you added.

## Designing the Main Layout (`activity_main.xml`)

Open `app/res/layout/activity_main.xml`. Remove the default `TextView` element. This layout will contain a `FrameLayout` to host our fragments and the `BottomNavigationView`.

```xml
<?xml version="1.0" encoding="utf-8"?>
<androidx.constraintlayout.widget.ConstraintLayout xmlns:android="http://schemas.android.com/apk/res/android"
    xmlns:app="http://schemas.android.com/apk/res-auto"
    xmlns:tools="http://schemas.android.com/tools"
    android:layout_width="match_parent"
    android:layout_height="match_parent"
    tools:context=".MainActivity">

    <!-- FrameLayout to host fragments -->
    <FrameLayout
        android:id="@+id/frame_container"
        android:layout_width="0dp"
        android:layout_height="0dp"
        app:layout_constraintTop_toTopOf="parent"
        app:layout_constraintStart_toStartOf="parent"
        app:layout_constraintEnd_toEndOf="parent"
        app:layout_constraintBottom_toTopOf="@+id/bottom_navigation" />

    <!-- Bottom Navigation View -->
    <com.google.android.material.bottomnavigation.BottomNavigationView
        android:id="@+id/bottom_navigation"
        android:layout_width="0dp"
        android:layout_height="wrap_content"
        android:background="@color/blue"
        app:itemIconTint="@android:color/white"
        app:itemIconSize="30dp"
        app:itemActiveIndicatorStyle="@style/itemActiveIndicatorStyle"
        app:menu="@menu/bottom_menu"
        app:layout_constraintBottom_toBottomOf="parent"
        app:layout_constraintEnd_toEndOf="parent"
        app:layout_constraintStart_toStartOf="parent" />

</androidx.constraintlayout.widget.ConstraintLayout>
```

**Key attributes for `BottomNavigationView`**:
*   `android:id="@+id/bottom_navigation"`: Unique identifier.
*   `app:menu="@menu/bottom_menu"`: Attaches the menu file created earlier.
*   `android:background="@color/blue"`: Sets the background color.
*   `app:itemIconTint="@android:color/white"`: Changes the icon color to white.
*   `app:itemIconSize="30dp"`: Adjusts the size of the icons.
*   `app:itemActiveIndicatorStyle="@style/itemActiveIndicatorStyle"`: Applies our custom yellow active indicator style.
*   `app:layout_constraint...`: Constraints to position the navigation bar at the bottom of the screen.

## Creating Fragments

We will create four blank fragments for our bottom navigation items. The "Add" item will demonstrate a `Toast` message instead of navigating to a fragment.

To create a blank fragment:
1.  Right-click on your app's package name (e.g., `com.example.bottomnavigation`).
2.  Select **New > Fragment > Blank Fragment**.
3.  Name the fragment and click **Finish**.

Create the following fragments:
*   `HomeFragment`
*   `ProfileFragment`
*   `DreamsFragment`
*   `SearchFragment`

For each fragment's layout (e.g., `fragment_home.xml`), you can customize it with a `TextView` showing the fragment's name to easily identify them during testing. Remove any unnecessary boilerplate code automatically generated in the Kotlin fragment files (e.g., `newInstance` methods, default `onCreate` parameters, `OnFragmentInteractionListener` interface if not needed).

## Implementing Logic in `MainActivity.kt`

The `MainActivity.kt` file will handle the interaction between the `BottomNavigationView` and the `FrameLayout` to display the correct fragments. This process is generally simpler than managing navigation with an action bar or toolbar.

We'll follow a four-step process:

1.  Declare and initialize the `BottomNavigationView`.
2.  Create a method to replace fragments in the `FrameLayout`.
3.  Set an item selected listener for the `BottomNavigationView`.
4.  Set an initial default fragment when the app starts.

Open `app/java/com.example.bottomnavigation/MainActivity.kt`.

```kotlin
package com.example.bottomnavigation

import androidx.appcompat.app.AppCompatActivity
import android.os.Bundle
import android.widget.Toast
import androidx.fragment.app.Fragment
import com.google.android.material.bottomnavigation.BottomNavigationView

class MainActivity : AppCompatActivity() {

    // Step 1: Declare and initialize BottomNavigationView
    private lateinit var bottomNavigationView: BottomNavigationView

    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        setContentView(R.layout.activity_main)

        bottomNavigationView = findViewById(R.id.bottom_navigation)

        // Step 3: Set on item selected listener
        bottomNavigationView.setOnItemSelectedListener { menuItem ->
            when (menuItem.itemId) {
                R.id.bottom_home -> {
                    replaceFragment(HomeFragment())
                    true
                }
                R.id.bottom_search -> {
                    replaceFragment(SearchFragment())
                    true
                }
                R.id.bottom_add -> {
                    Toast.makeText(this, "Upload image and video", Toast.LENGTH_SHORT).show()
                    true // Item handled
                }
                R.id.bottom_dreams -> {
                    replaceFragment(DreamsFragment())
                    true
                }
                R.id.bottom_profile -> {
                    replaceFragment(ProfileFragment())
                    true
                }
                else -> false // Item not handled
            }
        }

        // Step 4: Set an initial default fragment
        replaceFragment(HomeFragment())
    }

    // Step 2: Create a replaceFragment method
    private fun replaceFragment(fragment: Fragment) {
        // supportFragmentManager manages fragments within this activity.
        // beginTransaction() starts a sequence of fragment operations.
        // replace() swaps the current fragment in 'frame_container' with the new fragment.
        // commit() applies the changes to the fragment container.
        supportFragmentManager.beginTransaction().replace(R.id.frame_container, fragment).commit()
    }
}
```

**Explanation of the `replaceFragment` method:**

*   `supportFragmentManager`: This object is responsible for managing fragments associated with an activity.
*   `beginTransaction()`: Initiates a series of fragment operations. Common operations include adding, removing, or replacing fragments.
*   `.replace(R.id.frame_container, fragment)`: This method replaces the fragment currently displayed in the `FrameLayout` (identified by `R.id.frame_container`) with the `fragment` instance passed as an argument.
*   `.commit()`: Executes the pending fragment transaction.

**Explanation of the `setOnItemSelectedListener`:**

*   `bottomNavigationView.setOnItemSelectedListener { menuItem -> ... }`: This lambda is invoked whenever a bottom navigation item is clicked. The `menuItem` parameter provides information about the selected item.
*   `when (menuItem.itemId) { ... }`: A `when` expression (similar to a `switch` statement) is used to determine which item was clicked based on its ID defined in `bottom_menu.xml`.
*   `R.id.bottom_home -> { replaceFragment(HomeFragment()); true }`: For home, search, dreams, and profile, the `replaceFragment` method is called with the corresponding fragment. Returning `true` indicates that the selection event has been handled.
*   `R.id.bottom_add -> { Toast.makeText(this, "Upload image and video", Toast.LENGTH_SHORT).show(); true }`: For the "Add" item, a `Toast` message is displayed instead of a fragment.

## Running the Application

Now, run your application on an Android emulator or a physical device.

**Observe the following:**

*   **Initial Fragment**: The `HomeFragment` should be displayed by default, as it was set in the `onCreate` method.
*   **Active Indicator**: The active indicator (a yellow background behind the icon of the selected item) should be visible under the `Home` icon.
*   **Fragment Switching**: Tap on other navigation items (Search, Dreams, Profile). The `FrameLayout` should update to display the corresponding fragment, and the active indicator should move.
*   **Toast Message**: Click on the "Add" button. A short `Toast` message saying "Upload image and video" should appear at the bottom of the screen.

This setup provides a functional and easily understandable bottom navigation system for your Android application.

## Conclusion

This chapter demonstrated how to implement a basic bottom navigation bar in Android Studio using Kotlin. By customizing colors, themes, active indicators, and creating a menu and associated fragments, you can build a clean and intuitive user interface for your applications. The process of connecting menu items to fragment transactions provides a solid foundation for more complex navigation patterns.