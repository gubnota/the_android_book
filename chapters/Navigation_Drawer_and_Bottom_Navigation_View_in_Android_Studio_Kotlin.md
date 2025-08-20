# Navigation Drawer and Bottom Navigation View in Android Studio ｜ Kotlin

## Introduction

Welcome to this comprehensive guide where we'll explore the integration of two essential Android navigation patterns: the Navigation Drawer and the Bottom Navigation View. While creating these components separately is straightforward, combining them effectively within a single activity can pose unique challenges. This chapter will walk you through a practical, Kotlin-based implementation, building upon previous concepts to achieve a seamless user experience.

By the end of this chapter, you will have a fully functional application featuring:
*   A custom toolbar integrated with a Navigation Drawer.
*   A stylish Bottom Navigation View with a floating action button (FAB).
*   Dynamic fragment replacement based on both navigation components.
*   Handling of the back button with the Navigation Drawer.

Let's dive into building this powerful navigation system!

## Prerequisites

Before we begin coding, let's set up our Android Studio project and prepare the necessary resources.

### 1. Project Setup

1.  Open Android Studio and create a new project.
2.  Select the **Empty Views Activity** template.
3.  Click **Next**.
4.  Name your application "Navigation And Bottom".
5.  Ensure the language is set to **Kotlin**.
6.  Click **Finish**.

### 2. Resource Configuration

#### `colors.xml`

Add a new color entry for the custom theme and component coloring.

```xml
<resources>
    <!-- Default colors -->
    <color name="purple_200">#FFBB86FC</color>
    <color name="purple_500">#FF6200EE</color>
    <color name="purple_700">#FF3700B3</color>
    <color name="teal_200">#FF03DAC5</color>
    <color name="teal_700">#FF018786</color>
    <color name="black">#FF000000</color>
    <color name="white">#FFFFFFFF</color>

    <!-- Custom color -->
    <color name="green">#4FA853</color>
</resources>
```

#### `strings.xml`

Update the app name and add two strings required for the Navigation Drawer's open/close toggling.

```xml
<resources>
    <string name="app_name">Amazon</string>
    <string name="navigation_drawer_open">Open navigation drawer</string>
    <string name="navigation_drawer_close">Close navigation drawer</string>
</resources>
```

#### `themes.xml`

Modify your application's theme to remove the default Action Bar, as we will be implementing a custom one.

```xml
<resources xmlns:tools="http://schemas.android.com/tools">
    <!-- Base application theme. -->
    <style name="Theme.NavigationAndBottom" parent="Theme.MaterialComponents.DayNight.NoActionBar">
        <!-- Primary brand color. -->
        <item name="colorPrimary">@color/green</item>
        <item name="colorPrimaryVariant">@color/green</item>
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

Make sure to apply the same `NoActionBar` theme to `themes.xml (night)` as well if your project includes it.

#### `build.gradle (app)`

Enable View Binding, which simplifies interaction with views by generating a binding class for each XML layout file.

```gradle
android {
    // ... other configurations

    buildFeatures {
        viewBinding true
    }
}
```

After modifying the `build.gradle` file, click **Sync Now** to apply the changes.

#### Assets (Vector Drawables and Image)

We'll need a collection of icons for our navigation items and one image for the drawer header.

1.  **Image for Header:** Copy your desired header image (e.g., a company logo or profile picture) into the `res/drawable` folder.
2.  **Vector Assets:** Right-click on the `res/drawable` folder, select **New > Vector Asset**. Choose **Clip Art** and search for the following icons, adding them one by one:
    *   `ic_home`
    *   `ic_person`
    *   `ic_shopping_cart`
    *   `ic_menu`
    *   `ic_prime`
    *   `ic_fashion`
    *   `ic_electronics`
    *   `ic_fresh`
    *   `ic_beauty`
    *   `ic_furniture`
    *   `ic_add` (for the FAB)

## Menu Creation

Our application will feature two distinct menus: one for the Bottom Navigation View and another for the Navigation Drawer. Both require a dedicated menu resource file.

### 1. Create Menu Directory

Right-click on the `res` folder, select **New > Android Resource Directory**.
*   **Resource Type:** `menu`
*   **Directory Name:** `menu`
Click **OK**.

### 2. Bottom Navigation Menu (`bottom_menu.xml`)

This menu will contain four primary items, leaving a specific space for our Floating Action Button (FAB) in the middle.

Right-click on the `res/menu` folder, select **New > Menu Resource File**.
*   **File name:** `bottom_menu`
Click **OK**.

Add the following XML code to `bottom_menu.xml`:

```xml
<?xml version="1.0" encoding="utf-8"?>
<menu xmlns:android="http://schemas.android.com/apk/res/android">

    <item
        android:id="@+id/bottom_home"
        android:title="Home"
        android:icon="@drawable/ic_home"/>

    <item
        android:id="@+id/bottom_profile"
        android:title="Profile"
        android:icon="@drawable/ic_person"/>

    <!-- Placeholder for Floating Action Button -->
    <item
        android:id="@+id/bottom_placeholder"
        android:title=""
        android:enabled="true"/>

    <item
        android:id="@+id/bottom_cart"
        android:title="Cart"
        android:icon="@drawable/ic_shopping_cart"/>

    <item
        android:id="@+id/bottom_menu"
        android:title="Menu"
        android:icon="@drawable/ic_menu"/>

</menu>
```

### 3. Navigation Drawer Menu (`nav_menu.xml`)

This menu will house six items, grouped to enable single-item selection behavior, similar to radio buttons.

Right-click on the `res/menu` folder, select **New > Menu Resource File**.
*   **File name:** `nav_menu`
Click **OK**.

Add the following XML code to `nav_menu.xml`:

```xml
<?xml version="1.0" encoding="utf-8"?>
<menu xmlns:android="http://schemas.android.com/apk/res/android"
    xmlns:tools="http://schemas.android.com/tools"
    tools:showIn="navigation_view">

    <group android:checkableBehavior="single">
        <item
            android:id="@+id/nav_prime"
            android:icon="@drawable/ic_prime"
            android:title="Prime" />
        <item
            android:id="@+id/nav_fashion"
            android:icon="@drawable/ic_fashion"
            android:title="Fashion" />
        <item
            android:id="@+id/nav_electronics"
            android:icon="@drawable/ic_electronics"
            android:title="Electronics" />
        <item
            android:id="@+id/nav_fresh"
            android:icon="@drawable/ic_fresh"
            android:title="Fresh" />
        <item
            android:id="@+id/nav_beauty"
            android:icon="@drawable/ic_beauty"
            android:title="Beauty" />
        <item
            android:id="@+id/nav_furniture"
            android:icon="@drawable/ic_furniture"
            android:title="Furniture" />
    </group>
</menu>
```

## Layout Design (`activity_main.xml`)

The `activity_main.xml` layout is where all our components—the DrawerLayout, custom Toolbar, Fragment container, Bottom Navigation, FAB, and Navigation View—will be assembled. This is the most complex layout file, so pay close attention to the hierarchy.

```xml
<?xml version="1.0" encoding="utf-8"?>
<androidx.drawerlayout.widget.DrawerLayout
    xmlns:android="http://schemas.android.com/apk/res/android"
    xmlns:app="http://schemas.android.com/apk/res-auto"
    xmlns:tools="http://schemas.android.com/tools"
    android:id="@+id/drawer_layout"
    android:layout_width="match_parent"
    android:layout_height="match_parent"
    android:fitsSystemWindows="true"
    tools:openDrawer="start"
    tools:context=".MainActivity">

    <!-- Main content area -->
    <RelativeLayout
        android:layout_width="match_parent"
        android:layout_height="match_parent">

        <!-- Custom Toolbar -->
        <androidx.appcompat.widget.Toolbar
            android:id="@+id/app_toolbar"
            android:layout_width="match_parent"
            android:layout_height="?attr/actionBarSize"
            android:background="?attr/colorPrimary"
            android:elevation="4dp"
            android:theme="@style/ThemeOverlay.AppCompat.Dark.ActionBar"
            app:popupTheme="@style/ThemeOverlay.AppCompat.Light" />

        <!-- Fragment Container -->
        <FrameLayout
            android:id="@+id/fragment_container"
            android:layout_width="match_parent"
            android:layout_height="match_parent"
            android:layout_below="@+id/app_toolbar"
            android:layout_above="@+id/coordinator_layout"/>

        <!-- CoordinatorLayout for Bottom App Bar and FAB -->
        <androidx.coordinatorlayout.widget.CoordinatorLayout
            android:id="@+id/coordinator_layout"
            android:layout_width="match_parent"
            android:layout_height="wrap_content"
            android:layout_alignParentBottom="true">

            <!-- Bottom App Bar -->
            <com.google.android.material.bottomappbar.BottomAppBar
                android:id="@+id/bottom_app_bar"
                android:layout_width="match_parent"
                android:layout_height="wrap_content"
                android:layout_gravity="bottom"
                app:backgroundTint="@color/green"
                app:fabCradleMargin="10dp"
                app:fabCradleRoundedCornerRadius="50dp"
                app:fabAlignmentMode="center">

                <!-- Bottom Navigation View -->
                <com.google.android.material.bottomnavigation.BottomNavigationView
                    android:id="@+id/bottom_navigation"
                    android:layout_width="match_parent"
                    android:layout_height="wrap_content"
                    android:layout_marginEnd="16dp"
                    android:background="@android:color/transparent"
                    app:labelVisibilityMode="labeled"
                    app:menu="@menu/bottom_menu" />

            </com.google.android.material.bottomappbar.BottomAppBar>

            <!-- Floating Action Button -->
            <com.google.android.material.floatingactionbutton.FloatingActionButton
                android:id="@+id/fab"
                android:layout_width="wrap_content"
                android:layout_height="wrap_content"
                app:backgroundTint="@color/green"
                android:src="@drawable/ic_add"
                app:tint="@android:color/white"
                app:fabSize="normal"
                app:layout_anchor="@id/bottom_app_bar"
                app:maxImageSize="40dp" />

        </androidx.coordinatorlayout.widget.CoordinatorLayout>

    </RelativeLayout>

    <!-- Navigation Drawer View -->
    <com.google.android.material.navigation.NavigationView
        android:id="@+id/navigation_drawer"
        android:layout_width="wrap_content"
        android:layout_height="match_parent"
        android:layout_gravity="start"
        android:fitsSystemWindows="true"
        app:headerLayout="@layout/nav_header"
        app:menu="@menu/nav_menu"
        app:itemIconTint="@color/green"
        app:itemTextColor="@color/green"/>

</androidx.drawerlayout.widget.DrawerLayout>
```

### Navigation Drawer Header (`nav_header.xml`)

This layout defines the content that appears at the top of the Navigation Drawer.

Right-click on the `res/layout` folder, select **New > Layout Resource File**.
*   **File name:** `nav_header`
*   **Root element:** `LinearLayout`
Click **OK**.

Add the following XML code to `nav_header.xml`:

```xml
<?xml version="1.0" encoding="utf-8"?>
<LinearLayout xmlns:android="http://schemas.android.com/apk/res/android"
    android:layout_width="match_parent"
    android:layout_height="176dp"
    android:background="@color/green"
    android:gravity="bottom"
    android:orientation="vertical"
    android:padding="16dp"
    android:theme="@style/ThemeOverlay.AppCompat.Dark">

    <ImageView
        android:layout_width="wrap_content"
        android:layout_height="wrap_content"
        android:layout_gravity="center"
        android:src="@drawable/your_header_image" /> <!-- Replace with your image drawable -->

</LinearLayout>
```

Remember to replace `your_header_image` with the actual name of your header image drawable (e.g., `android:src="@drawable/amazon_logo"`).

## Fragment Creation

We'll need multiple fragments to represent the different sections of our application that will be loaded into the `FrameLayout`.

### 1. Create Blank Fragments

Right-click on your app's package (e.g., `com.example.navigationandbottom`), select **New > Fragment > Fragment (Blank)**.

Create the following 7 fragments:
*   `HomeFragment`
*   `ProfileFragment`
*   `CartFragment`
*   `MenuFragment`
*   `PrimeFragment`
*   `FashionFragment`
*   `ElectronicsFragment`

For each fragment, click **Finish** after naming.

### 2. Customize Fragment Layouts

For demonstration purposes, we'll simplify each fragment's layout to just a `TextView` displaying its name. This allows us to visually confirm which fragment is currently loaded.

Open each fragment's layout XML file (e.g., `fragment_home.xml`, `fragment_profile.xml`, etc.) and replace its content with the following structure, updating the `text` attribute accordingly:

```xml
<!-- Example for fragment_home.xml -->
<?xml version="1.0" encoding="utf-8"?>
<FrameLayout xmlns:android="http://schemas.android.com/apk/res/android"
    xmlns:tools="http://schemas.android.com/tools"
    android:layout_width="match_parent"
    android:layout_height="match_parent"
    tools:context=".HomeFragment">

    <TextView
        android:layout_width="wrap_content"
        android:layout_height="wrap_content"
        android:layout_gravity="center"
        android:text="Home Fragment"
        android:textColor="@color/green"
        android:textSize="24sp"
        android:textStyle="bold" />

</FrameLayout>
```

Repeat this for all 7 fragment layouts, ensuring the `android:text` attribute reflects the fragment's name (e.g., "Profile Fragment", "Cart Fragment", etc.).

## Main Activity Logic (`MainActivity.kt`)

This is the core of our application, where we will bring together all the UI components, handle user interactions, and manage fragment transactions.

### 1. Implement Listener and Declare Variables

Open `MainActivity.kt`. First, implement the `NavigationView.OnNavigationItemSelectedListener` interface and declare necessary variables for View Binding and Fragment Manager.

```kotlin
package com.example.navigationandbottom

import androidx.appcompat.app.AppCompatActivity
import android.os.Bundle
import android.view.MenuItem
import android.widget.Toast
import androidx.appcompat.app.ActionBarDrawerToggle
import androidx.core.view.GravityCompat
import androidx.fragment.app.Fragment
import androidx.fragment.app.FragmentManager
import com.example.navigationandbottom.databinding.ActivityMainBinding
import com.google.android.material.navigation.NavigationView

class MainActivity : AppCompatActivity(), NavigationView.OnNavigationItemSelectedListener {

    private lateinit var fragmentManager: FragmentManager
    private lateinit var binding: ActivityMainBinding

    // ... rest of the class
}
```

### 2. Setup View Binding

In the `onCreate` method, initialize View Binding and set the content view.

```kotlin
class MainActivity : AppCompatActivity(), NavigationView.OnNavigationItemSelectedListener {
    // ... variables

    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        binding = ActivityMainBinding.inflate(layoutInflater)
        setContentView(binding.root)

        // ... rest of onCreate
    }

    // ... other methods
}
```

### 3. Custom Toolbar and Navigation Drawer Toggle

Configure our custom Toolbar to act as the `SupportActionBar` and set up the `ActionBarDrawerToggle` for the Navigation Drawer.

```kotlin
class MainActivity : AppCompatActivity(), NavigationView.OnNavigationItemSelectedListener {
    // ... variables

    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        binding = ActivityMainBinding.inflate(layoutInflater)
        setContentView(binding.root)

        // Set custom toolbar as action bar
        setSupportActionBar(binding.appToolbar)

        // Setup ActionBarDrawerToggle for Navigation Drawer
        val toggle = ActionBarDrawerToggle(
            this,
            binding.drawerLayout,
            binding.appToolbar,
            R.string.navigation_drawer_open,
            R.string.navigation_drawer_close
        )
        binding.drawerLayout.addDrawerListener(toggle)
        toggle.syncState()

        // Set listener for Navigation Drawer items
        binding.navigationDrawer.setNavigationItemSelectedListener(this)

        // ... rest of onCreate
    }

    // ... other methods
}
```

### 4. `onBackPressed` Handling

Override the `onBackPressed` method to control the behavior when the user presses the device's back button. If the Navigation Drawer is open, it should close; otherwise, the app should exit.

```kotlin
class MainActivity : AppCompatActivity(), NavigationView.OnNavigationItemSelectedListener {
    // ...

    override fun onBackPressed() {
        if (binding.drawerLayout.isDrawerOpen(GravityCompat.START)) {
            binding.drawerLayout.closeDrawer(GravityCompat.START)
        } else {
            super.onBackPressed()
        }
    }
}
```

### 5. `openFragment` Helper Method

Create a reusable function to handle fragment transactions. This method will replace the current fragment in our `fragment_container` with a new one.

```kotlin
class MainActivity : AppCompatActivity(), NavigationView.OnNavigationItemSelectedListener {
    // ...

    private fun openFragment(fragment: Fragment) {
        val transaction = fragmentManager.beginTransaction()
        transaction.replace(R.id.fragment_container, fragment)
        transaction.commit()
    }
}
```

### 6. `onNavigationItemSelected` (Navigation Drawer Logic)

Implement the `onNavigationItemSelected` method, which is triggered when an item in the Navigation Drawer is selected. We'll use a `when` statement to handle different item clicks. Some items will open fragments, while others will show a `Toast`.

```kotlin
class MainActivity : AppCompatActivity(), NavigationView.OnNavigationItemSelectedListener {
    // ...

    override fun onNavigationItemSelected(item: MenuItem): Boolean {
        when (item.itemId) {
            R.id.nav_prime -> openFragment(PrimeFragment())
            R.id.nav_fashion -> openFragment(FashionFragment())
            R.id.nav_electronics -> openFragment(ElectronicsFragment())
            R.id.nav_fresh -> Toast.makeText(this, "Fresh is clicked!", Toast.LENGTH_SHORT).show()
            R.id.nav_beauty -> Toast.makeText(this, "Beauty is clicked!", Toast.LENGTH_SHORT).show()
            R.id.nav_furniture -> Toast.makeText(this, "Furniture is clicked!", Toast.LENGTH_SHORT).show()
        }
        binding.drawerLayout.closeDrawer(GravityCompat.START) // Close drawer after item selection
        return true
    }
}
```

### 7. Bottom Navigation View Logic

Set up the `setOnItemSelectedListener` for the `BottomNavigationView`. Similar to the Navigation Drawer, this will handle fragment replacement based on the selected item.

```kotlin
class MainActivity : AppCompatActivity(), NavigationView.OnNavigationItemSelectedListener {
    // ...

    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        binding = ActivityMainBinding.inflate(layoutInflater)
        setContentView(binding.root)

        // ... Toolbar and Navigation Drawer setup

        // Bottom Navigation View setup
        binding.bottomNavigation.background = null // Make transparent to show BottomAppBar's background
        binding.bottomNavigation.setOnItemSelectedListener { item ->
            when (item.itemId) {
                R.id.bottom_home -> openFragment(HomeFragment())
                R.id.bottom_profile -> openFragment(ProfileFragment())
                R.id.bottom_cart -> openFragment(CartFragment())
                R.id.bottom_menu -> openFragment(MenuFragment())
            }
            true
        }

        // ... Initial fragment load and FAB click listener
    }

    // ... other methods
}
```

### 8. Floating Action Button (FAB) Logic

Add an `OnClickListener` to the FAB to trigger an action, in this case, a simple `Toast` message.

```kotlin
class MainActivity : AppCompatActivity(), NavigationView.OnNavigationItemSelectedListener {
    // ...

    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        binding = ActivityMainBinding.inflate(layoutInflater)
        setContentView(binding.root)

        // ... Toolbar, Navigation Drawer, and Bottom Navigation setup

        // FAB click listener
        binding.fab.setOnClickListener {
            Toast.makeText(this, "Categories!", Toast.LENGTH_SHORT).show()
        }

        // ... Initial fragment load
    }

    // ... other methods
}
```

### 9. Initial Fragment Load

Finally, ensure that a default fragment (e.g., `HomeFragment`) is displayed when the application starts. Initialize the `fragmentManager` and call `openFragment`.

```kotlin
class MainActivity : AppCompatActivity(), NavigationView.OnNavigationItemSelectedListener {
    // ...

    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        binding = ActivityMainBinding.inflate(layoutInflater)
        setContentView(binding.root)

        // ... All setup code for Toolbar, Nav Drawer, Bottom Nav, FAB

        // Initialize fragmentManager and load initial fragment
        fragmentManager = supportFragmentManager
        openFragment(HomeFragment())
    }

    // ... other methods
}
```

Your `MainActivity.kt` should now look complete, integrating all the pieces together.

## Conclusion

Congratulations! You have successfully implemented a sophisticated navigation system in your Android application, combining a Navigation Drawer, a custom Toolbar, a Bottom Navigation View, and a Floating Action Button. This setup provides a robust and user-friendly way to navigate through different sections of your app using fragments.

When you run the application, you will observe:
*   The `HomeFragment` loaded by default.
*   The custom toolbar with a hamburger icon to open the Navigation Drawer.
*   The Bottom Navigation View displaying its items, with the FAB seamlessly integrated.
*   Clicking on Bottom Navigation items will replace the fragment in the main content area.
*   Clicking the FAB will show a Toast message.
*   Opening the Navigation Drawer and selecting an item will also replace the fragment or show a Toast, then close the drawer.
*   The back button correctly closes the drawer if open, or exits the app otherwise.

This combined approach allows for flexible and intuitive navigation, catering to various user needs and application complexities. You can now expand upon this foundation to build rich, multi-screen Android applications.