# Navigation Drawer in Android Studio using Kotlin | Explanation

## Introduction to Navigation Drawers

A navigation drawer is a UI panel that slides out from the side of the screen, typically from the left. It provides a convenient way to present an app's primary navigation destinations, allowing users to quickly switch between different sections or functionalities. It commonly consists of a header area (often with a user profile or app branding) and a list of menu items, which usually correspond to various fragments or activities within the application.

While Android Studio offers predefined templates for navigation drawers, building one from scratch provides a deeper understanding of its components and offers greater flexibility for customization. This chapter will guide you through the process of creating a navigation drawer with four distinct fragments and an additional toast action.

## Project Setup and Prerequisites

Before diving into the core implementation, we need to set up our project and define some essential resources.

### Initial Project Creation

1.  Open Android Studio.
2.  Select `MD (Material Design) Activity` as your initial template. This provides a good starting point with Material Design components.
3.  Click `Next`.
4.  Name your project "Navigation Drawer".
5.  Click `Finish`.

### Customizing `colors.xml`

We will define a custom color for our application's theme.

1.  Navigate to `res/values/colors.xml`.
2.  Duplicate an existing color line (e.g., using `Ctrl + D` or `Cmd + D`).
3.  Rename the new color to `blue`.
4.  Set its hex code to `#1A90F1`.

```xml
<!-- res/values/colors.xml -->
<resources>
    <!-- ... other colors ... -->
    <color name="blue">#1A90F1</color>
</resources>
```

### Adding Strings to `strings.xml`

We need two strings that will serve as accessibility descriptions for opening and closing the navigation drawer.

1.  Navigate to `res/values/strings.xml`.
2.  Add the following two string resources:

```xml
<!-- res/values/strings.xml -->
<resources>
    <!-- ... other strings ... -->
    <string name="open_navigation_drawer">Open navigation drawer</string>
    <string name="close_navigation_drawer">Close navigation drawer</string>
</resources>
```

### Configuring `themes.xml`

We will customize the app theme to use a custom toolbar instead of the default action bar.

1.  Navigate to `res/values/themes.xml`.
2.  Ensure the parent theme is set to `NoActionBar`. This is crucial because we will be implementing a custom toolbar.
3.  Uncomment and modify the `colorPrimary` item to use our newly defined `blue` color.
4.  Duplicate the `colorPrimary` line and change the `item name` to `colorPrimaryVariant`.
5.  Duplicate the `colorPrimaryVariant` line and change the `item name` to `android:statusBarColor`. This ensures the status bar matches our primary color.

```xml
<!-- res/values/themes.xml -->
<resources xmlns:tools="http://schemas.android.com/tools">
    <style name="Theme.NavigationDrawer" parent="Theme.MaterialComponents.DayNight.NoActionBar">
        <!-- Customize your theme here. -->
        <item name="colorPrimary">@color/blue</item>
        <item name="colorPrimaryVariant">@color/blue</item>
        <item name="android:statusBarColor" tools:targetApi="l">@color/blue</item>
        <!-- ... other items ... -->
    </style>
</resources>
```

### Importing Assets

We will need a logo image for the navigation header and several vector icons for our menu items.

1.  **Logo Image:** Copy your desired logo image (e.g., a PNG or JPG) into the `res/drawable` folder. (You might need to download this from a provided link if following along with a specific tutorial).
2.  **Vector Assets (Icons):**
    *   Right-click on the `res/drawable` folder.
    *   Select `New` > `Vector Asset`.
    *   Click on the `Clip Art` icon.
    *   Search for and add the following icons: `home`, `settings`, `share`, `info`, and `exit`. These will represent our menu items.

Once all prerequisites are in place, you can close all open tabs to start fresh.

## Designing the Navigation Drawer Components

A navigation drawer is composed of two primary parts: the menu items themselves and a header that appears at the top of the drawer.

### Creating the Navigation Menu (`name_menu.xml`)

First, we'll define the structure and items for our navigation menu.

1.  **Create Menu Resource Directory:**
    *   Right-click on the `res` folder.
    *   Select `New` > `Android Resource Directory`.
    *   Choose `menu` as the `Resource type`.
    *   Click `OK`.
2.  **Create Menu Resource File:**
    *   Right-click on the newly created `res/menu` folder.
    *   Select `New` > `Menu resource file`.
    *   Name it `name_menu`.
    *   Click `OK`.
3.  **Define Menu Items:** Inside `name_menu.xml`, we will create a group of four fragment-based items and a separate "Log Out" item.

    *   Set `tools:showIn` to `navigation_view`. This helps in design preview.
    *   Create a `<group>` tag. Set its `android:checkableBehavior` to `single` to ensure only one item can be selected at a time, mimicking radio button behavior.
    *   Inside this group, add four `<item>` tags for `Home`, `Settings`, `Share`, and `About`, assigning unique IDs, icons (from our vector assets), and titles.
    *   After the group, add an empty `<item>` with just a `title=""`. This will serve as a visual separator line.
    *   Below the separator, create another `<item>` that contains a nested `<menu>`.
    *   Inside this nested menu, add a final `<item>` for `Log Out`, providing its ID, `exit` icon, and title.

```xml
<!-- res/menu/name_menu.xml -->
<menu xmlns:android="http://schemas.android.com/apk/res/android"
    xmlns:tools="http://schemas.android.com/tools"
    tools:showIn="navigation_view">

    <group android:checkableBehavior="single">
        <item
            android:id="@+id/nav_home"
            android:icon="@drawable/ic_home"
            android:title="Home" />
        <item
            android:id="@+id/nav_settings"
            android:icon="@drawable/ic_settings"
            android:title="Settings" />
        <item
            android:id="@+id/nav_share"
            android:icon="@drawable/ic_share"
            android:title="Share" />
        <item
            android:id="@+id/nav_about"
            android:icon="@drawable/ic_info"
            android:title="About" />
    </group>

    <item android:title=""> <!-- Separator line -->
        <menu>
            <item
                android:id="@+id/nav_logout"
                android:icon="@drawable/ic_exit"
                android:title="Log Out" />
        </menu>
    </item>
</menu>
```

### Building the Navigation Header (`name_header.xml`)

Next, we'll design the visual header that appears at the top of the sliding navigation drawer.

1.  **Create Layout Resource File:**
    *   Right-click on the `res/layout` folder.
    *   Select `New` > `Layout resource file`.
    *   Name it `name_header`.
    *   Choose `LinearLayout` as the `Root element`.
    *   Click `OK`.
2.  **Define Header Content:** Inside `name_header.xml`, we'll add an `ImageView` for our logo and two `TextViews` for a name and email.

    *   Set the `LinearLayout`'s `android:layout_height` to `177dp`.
    *   Apply a `background` color using our `@color/blue` resource. You can also use a background image if preferred.
    *   Add an `ImageView` with `wrap_content` for width and height, setting its `src` to your logo drawable.
    *   Add two `TextViews` below the image for a name and email, styling them appropriately (e.g., text color, text size, layout margins).

```xml
<!-- res/layout/name_header.xml -->
<LinearLayout xmlns:android="http://schemas.android.com/apk/res/android"
    android:layout_width="match_parent"
    android:layout_height="177dp"
    android:background="@color/blue"
    android:gravity="bottom"
    android:orientation="vertical"
    android:padding="16dp"
    android:theme="@style/ThemeOverlay.AppCompat.Dark">

    <ImageView
        android:layout_width="wrap_content"
        android:layout_height="wrap_content"
        android:contentDescription="@string/app_name"
        android:src="@drawable/your_logo_image" /> <!-- Replace 'your_logo_image' -->

    <TextView
        android:layout_width="match_parent"
        android:layout_height="wrap_content"
        android:paddingTop="8dp"
        android:text="User Name"
        android:textAppearance="@style/TextAppearance.AppCompat.Body1"
        android:textColor="@android:color/white" />

    <TextView
        android:layout_width="wrap_content"
        android:layout_height="wrap_content"
        android:text="user.email@example.com"
        android:textColor="@android:color/white" />
</LinearLayout>
```

## Integrating Components into `activity_main.xml`

The `activity_main.xml` layout file will serve as the main container for our navigation drawer, toolbar, and the area where fragments will be displayed.

1.  Open `res/layout/activity_main.xml`.
2.  The root element should be a `DrawerLayout`. If not, change it.
    *   Assign it an `android:id` (e.g., `@+id/drawer_layout`).
    *   Set `android:fitsSystemWindows="true"`. This property ensures that the view's padding is adjusted to prevent content from overlapping system windows (like the status bar).
    *   Set `tools:openDrawer="start"` to preview the drawer in the design view.

Inside the `DrawerLayout`, we will have two main children: a `LinearLayout` that holds our custom toolbar and a `FrameLayout` for fragment display, and finally, the `NavigationView` itself.

### Custom Toolbar Implementation

We will use a custom `Toolbar` instead of Android's default `ActionBar`.

1.  Inside the `DrawerLayout`, add a `LinearLayout` with `android:orientation="vertical"`.
2.  Inside this `LinearLayout`, add a `Toolbar`.
    *   Set `android:layout_width="match_parent"` and `android:layout_height="?attr/actionBarSize"` (which is typically `56dp`).
    *   Assign it an `android:id` (e.g., `@+id/toolbar`).
    *   Set `android:background="?attr/colorPrimary"` and `android:theme="@style/ThemeOverlay.AppCompat.Dark.ActionBar"`.
    *   Add `app:popupTheme="@style/ThemeOverlay.AppCompat.Light"` for popup menus.

### FrameLayout as Fragment Container

Below the `Toolbar` within the `LinearLayout`, add a `FrameLayout`. This will act as the container where our fragments will be dynamically loaded and replaced.

1.  Set `android:layout_width="match_parent"` and `android:layout_height="match_parent"`.
2.  Assign it an `android:id` (e.g., `@+id/fragment_container`).

### NavigationView Configuration

Finally, outside the `LinearLayout` but still inside the `DrawerLayout`, add the `NavigationView`. This is where our menu and header will be combined.

1.  Set `android:layout_width="wrap_content"` and `android:layout_height="match_parent"`.
2.  Set `android:layout_gravity="start"` to make it slide out from the left.
3.  Reference our previously created header layout using `app:headerLayout="@layout/name_header"`.
4.  Reference our menu using `app:menu="@menu/name_menu"`.
5.  Optionally, set `app:itemIconTint="@color/blue"` and `app:itemTextColor="@color/blue"` to apply our custom blue color to the navigation view's icons and text.

The complete `activity_main.xml` should look something like this:

```xml
<!-- res/layout/activity_main.xml -->
<androidx.drawerlayout.widget.DrawerLayout xmlns:android="http://schemas.android.com/apk/res/android"
    xmlns:app="http://schemas.android.com/apk/res-auto"
    xmlns:tools="http://schemas.android.com/tools"
    android:id="@+id/drawer_layout"
    android:layout_width="match_parent"
    android:layout_height="match_parent"
    android:fitsSystemWindows="true"
    tools:openDrawer="start">

    <LinearLayout
        android:layout_width="match_parent"
        android:layout_height="match_parent"
        android:orientation="vertical">

        <androidx.appcompat.widget.Toolbar
            android:id="@+id/toolbar"
            android:layout_width="match_parent"
            android:layout_height="?attr/actionBarSize"
            android:background="?attr/colorPrimary"
            android:elevation="4dp"
            android:theme="@style/ThemeOverlay.AppCompat.Dark.ActionBar"
            app:popupTheme="@style/ThemeOverlay.AppCompat.Light" />

        <FrameLayout
            android:id="@+id/fragment_container"
            android:layout_width="match_parent"
            android:layout_height="match_parent" />
    </LinearLayout>

    <com.google.android.material.navigation.NavigationView
        android:id="@+id/nav_view"
        android:layout_width="wrap_content"
        android:layout_height="match_parent"
        android:layout_gravity="start"
        android:fitsSystemWindows="true"
        app:headerLayout="@layout/name_header"
        app:menu="@menu/name_menu"
        app:itemIconTint="@color/blue"
        app:itemTextColor="@color/blue" />

</androidx.drawerlayout.widget.DrawerLayout>
```

## Setting up Fragments

We need to create the individual fragment classes and their corresponding layout files that will be displayed when a user selects a menu item.

1.  **Create Fragment Files:**
    *   Right-click on your package name (e.g., `com.example.navigationdrawer`).
    *   Select `New` > `Fragment` > `Fragment (Blank)`.
    *   Create four fragments: `HomeFragment`, `SettingsFragment`, `ShareFragment`, and `AboutFragment`.
2.  **Customize Fragment Layouts:**
    *   Open each fragment's layout file (e.g., `fragment_home.xml`).
    *   Simply add a `TextView` in the center of each layout, displaying the fragment's name (e.g., "Home Fragment"). This will help you visually confirm which fragment is active.
3.  **Clean up Fragment Code:**
    *   Open each fragment's Kotlin file (e.g., `HomeFragment.kt`).
    *   Remove any unnecessary boilerplate code that Android Studio generates, such as `onCreate` arguments or `newInstance` factory methods, if you don't intend to use them. Keep only the `onCreateView` method and `companion object` (if present and useful).

## Implementing Navigation Logic in `MainActivity.kt`

The core logic for handling the navigation drawer, toolbar, and fragment transactions resides in `MainActivity.kt`. We will implement this in a step-by-step manner.

### Overview of Steps

1.  Declare and initialize `DrawerLayout`.
2.  Initialize the `Toolbar` and set it as the app's action bar.
3.  Initialize the `NavigationView` and set its item selection listener.
4.  Set up `ActionBarDrawerToggle` to link the drawer with the toolbar.
5.  Create a `replaceFragment` method to handle fragment transactions.
6.  Override `onBackPressedDispatcher` to handle the back button behavior (closing the drawer if open).
7.  Set a default fragment to be displayed when the app launches.
8.  Implement the `onNavigationItemSelected` method to handle clicks on navigation menu items.

### Step 1: Initialize DrawerLayout

Declare a `lateinit var` for `DrawerLayout` and initialize it in `onCreate`.

```kotlin
// Inside MainActivity class
private lateinit var drawerLayout: DrawerLayout

override fun onCreate(savedInstanceState: Bundle?) {
    super.onCreate(savedInstanceState)
    setContentView(R.layout.activity_main)

    drawerLayout = findViewById(R.id.drawer_layout)
    // ... rest of onCreate
}
```

### Step 2: Initialize and Set Toolbar

Initialize the `Toolbar` and set it as the support action bar for the activity.

```kotlin
// Inside onCreate
val toolbar: Toolbar = findViewById(R.id.toolbar)
setSupportActionBar(toolbar)
```

### Step 3: Configure NavigationView Listener

Implement the `NavigationView.OnNavigationItemSelectedListener` interface in `MainActivity` and initialize the `NavigationView`.

```kotlin
// MainActivity class declaration
class MainActivity : AppCompatActivity(), NavigationView.OnNavigationItemSelectedListener {
    // ...

    override fun onCreate(savedInstanceState: Bundle?) {
        // ...
        val navigationView: NavigationView = findViewById(R.id.nav_view)
        navigationView.setNavigationItemSelectedListener(this)
    }
}
```

### Step 4: Implement `ActionBarDrawerToggle`

The `ActionBarDrawerToggle` class is responsible for creating the "hamburger" icon and synchronizing its state with the navigation drawer's open/close status.

```kotlin
// Inside onCreate, after setting support action bar and nav listener
val toggle = ActionBarDrawerToggle(
    this,
    drawerLayout,
    toolbar,
    R.string.open_navigation_drawer, // String for opening
    R.string.close_navigation_drawer // String for closing
)
drawerLayout.addDrawerListener(toggle) // Add toggle as a drawer listener
toggle.syncState() // Synchronize the state (hamburger icon initially)
```

### Step 5: Create `replaceFragment` Method

This helper method will manage the dynamic replacement of fragments within our `FrameLayout`.

```kotlin
// Inside MainActivity class
private fun replaceFragment(fragment: Fragment) {
    supportFragmentManager.beginTransaction()
        .replace(R.id.fragment_container, fragment)
        .commit()
}
```

### Step 6: Handle Back Press (`onBackPressedDispatcher`)

When the back button is pressed, if the navigation drawer is open, we should close it first. If it's closed, the default back behavior (e.g., exiting the app) should occur.

```kotlin
// Inside MainActivity class
override fun onBackPressed() {
    if (drawerLayout.isDrawerOpen(GravityCompat.START)) {
        drawerLayout.closeDrawer(GravityCompat.START)
    } else {
        super.onBackPressed()
    }
}
```

### Step 7: Set Default Fragment on Launch

When the application first launches, the `HomeFragment` should be displayed by default. This is typically done within the `onCreate` method, checking if `savedInstanceState` is `null` to avoid replacing the fragment on configuration changes (like screen rotation).

```kotlin
// Inside onCreate, after toggle.syncState()
if (savedInstanceState == null) {
    replaceFragment(HomeFragment())
    // Select the home item in the navigation view visually
    val navigationView: NavigationView = findViewById(R.id.nav_view)
    navigationView.setCheckedItem(R.id.nav_home)
}
```

### Step 8: Handle Navigation Item Selection (`onNavigationItemSelected`)

This crucial method, required by `NavigationView.OnNavigationItemSelectedListener`, determines what happens when a user clicks on a menu item.

```kotlin
// Inside MainActivity class, override this function
override fun onNavigationItemSelected(item: MenuItem): Boolean {
    when (item.itemId) {
        R.id.nav_home -> replaceFragment(HomeFragment())
        R.id.nav_settings -> replaceFragment(SettingsFragment())
        R.id.nav_share -> replaceFragment(ShareFragment())
        R.id.nav_about -> replaceFragment(AboutFragment())
        R.id.nav_logout -> {
            Toast.makeText(this, "Logged Out!", Toast.LENGTH_SHORT).show()
        }
    }
    // Close the drawer after an item is selected
    drawerLayout.closeDrawer(GravityCompat.START)
    return true // Indicate that the item selection was handled
}
```

## Running and Testing the Application

With all the components and logic in place, it's time to run your application on an emulator or a physical device.

1.  **Initial State:** Observe that the `HomeFragment` is displayed by default, and the toolbar shows the "hamburger" icon.
2.  **Open Drawer:** Tap the "hamburger" icon or swipe from the left edge of the screen. The navigation drawer should smoothly slide open, displaying your custom header with the logo and text, followed by the menu items.
3.  **Navigate Fragments:** Click on "Settings", "Share", and "About" items. Confirm that the respective fragments are loaded into the `FrameLayout` container.
4.  **Log Out Toast:** Click on the "Log Out" item. Verify that a "Logged Out!" toast message appears at the bottom of the screen.
5.  **Drawer Closure:** Notice that after selecting any menu item (except "Log Out" which is a toast), the navigation drawer automatically closes.
6.  **Back Button:**
    *   If the drawer is open, pressing the back button should close the drawer.
    *   If the drawer is closed, pressing the back button should perform the default system back action (e.g., minimize or exit the app).

By following these steps, you have successfully created a functional and well-structured navigation drawer in your Android application using Kotlin.