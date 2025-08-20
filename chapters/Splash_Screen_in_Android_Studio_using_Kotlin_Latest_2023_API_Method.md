# Splash Screen in Android Studio using Kotlin ｜ Latest 2023 API Method

Welcome to this chapter, where we will dive into creating a splash screen for your Android application using the official Android API method. Traditionally, splash screens involved creating a separate activity and managing it with a Handler. However, Android has simplified this process significantly with a dedicated API, allowing you to implement a splash screen in just a few simple steps.

This guide is part of a comprehensive Kotlin series designed to cover essential topics from beginner to advanced levels. Once you're confident with the fundamental concepts, we'll transition to building complete Kotlin projects.

Let's begin by setting up our project.

## Setting Up Your Android Project

When starting a new Android project, beginners often encounter confusion between "Empty Activity" and "Empty Views Activity." Let's clarify this, especially with the latest Android Studio versions.

In the latest Android Studio versions, such as Flamingo, the template named "Empty Activity" is typically configured for Jetpack Compose projects. While we will cover Jetpack Compose in a separate series, for traditional View-based Android development, the template you're looking for is now named "Empty Views Activity."

*   **For Latest Android Studio (e.g., Flamingo and later):** Select `Empty Views Activity`.
*   **For Older Android Studio Versions:** Select `Empty Activity`.

After selecting the appropriate template, click **Next**. Name your project (e.g., "Snapchat Splash Screen"), ensure the language is set to **Kotlin**, and then click **Finish**. Once the project loads, you can close any open tabs, as we'll proceed step-by-step.

## Implementing the Splash Screen: Six Steps

Implementing a splash screen using the official API involves six distinct steps. Let's walk through each one.

### Step 1: Adding Your Logo to the Drawable Folder

The first step is to place your application's logo or icon within the `drawable` folder of your project.

1.  Navigate to your project's `res` folder, then open the `drawable` directory.
2.  Copy your desired logo image file (e.g., `snapchat_logo.png`) and paste it into the `drawable` folder.

**Important Note on Icon Size:** When using the latest splash screen method, icon size is crucial to prevent overlapping issues. We will discuss the specific recommended icon sizes at the end of this chapter.

### Step 2: Adding the Splash Screen API Dependency

Next, we need to add the official Splash Screen API dependency to your project's `build.gradle` (Module) file.

1.  Open your project's `build.gradle (Module: app)` file.
2.  Locate the `dependencies` block.
3.  Add the following dependency. You can always find the latest version on the official Android documentation website for `SplashScreenCompat`:

    ```gradle
    // build.gradle (Module: app)
    dependencies {
        // ... other dependencies
        implementation 'androidx.core:core-splashscreen:1.0.1' // Use the latest version available
    }
    ```

4.  Click **Sync Now** to sync your project with the new dependency.

### Step 3: Defining Custom Colors in `colors.xml`

For a custom splash screen, you'll often want to define specific colors. In our example, we'll add a yellow color to mimic the Snapchat splash screen.

1.  Open your project's `res/values/colors.xml` file.
2.  Add a new color entry:

    ```xml
    <!-- res/values/colors.xml -->
    <?xml version="1.0" encoding="utf-8"?>
    <resources>
        <!-- ... other colors -->
        <color name="yellow">#FFFFC00</color>
    </resources>
    ```

### Step 4: Defining the Splash Screen Theme

This is a very important step where we define the visual aspects of our splash screen, including its background and icon.

Our app's default theme (often `Theme.AppName` or similar) is applied to our entire application, including the `MainActivity`. However, a splash screen requires specific full-screen properties, a custom background color, and a logo. Therefore, we will create a *separate style* specifically for our splash screen.

1.  Open your project's `res/values/themes.xml` file.
2.  Add a new style definition for your splash screen. This style must inherit from `Theme.SplashScreen` (from the `androidx.core:core-splashscreen` library).

    ```xml
    <!-- res/values/themes.xml -->
    <?xml version="1.0" encoding="utf-8"?>
    <resources>
        <!-- ... other themes -->

        <style name="Theme.App.SplashScreen" parent="Theme.SplashScreen">
            <!-- Set the splash screen background color -->
            <item name="windowSplashScreenBackground">@color/yellow</item>

            <!-- Set the animated icon for the splash screen -->
            <item name="windowSplashScreenAnimatedIcon">@drawable/snapchat_logo</item>
            <!-- Optional: Use a static icon without animation if preferred -->
            <!-- <item name="windowSplashScreenIconBackgroundColor">@color/your_icon_background_color</item> -->

            <!-- Specify the theme to display AFTER the splash screen -->
            <item name="postSplashScreenTheme">@style/Theme.SnapchatSplashScreen</item>
        </style>
    </resources>
    ```

    Let's break down the three key parameters used here:
    *   `windowSplashScreenBackground`: Defines the background color of the splash screen. We've set it to our `yellow` color.
    *   `windowSplashScreenAnimatedIcon`: Specifies the drawable or animation resource to display as the icon on the splash screen. You can use an animated vector drawable or a simple static image. We've used `@drawable/snapchat_logo`.
    *   `postSplashScreenTheme`: This crucial item defines which theme should be applied to your `MainActivity` *after* the splash screen has finished. This should typically be your app's main theme (e.g., `@style/Theme.SnapchatSplashScreen` or whatever your primary application theme is named).

### Step 5: Applying the Splash Screen Theme in Android Manifest

Now, we need to tell Android to use our newly created splash screen theme for the `MainActivity` when the app first launches.

1.  Open your project's `AndroidManifest.xml` file.
2.  Locate the `<activity>` tag for your `MainActivity`.
3.  Add the `android:theme` attribute, pointing to your splash screen theme:

    ```xml
    <!-- AndroidManifest.xml -->
    <?xml version="1.0" encoding="utf-8"?>
    <manifest xmlns:android="http://schemas.android.com/apk/res/android"
        xmlns:tools="http://schemas.android.com/tools">

        <application
            <!-- ... other attributes -->
            android:theme="@style/Theme.SnapchatSplashScreen"> <!-- This is your app's default theme -->

            <activity
                android:name=".MainActivity"
                android:exported="true"
                android:theme="@style/Theme.App.SplashScreen"> <!-- Apply the splash screen theme here -->
                <intent-filter>
                    <action android:name="android.intent.action.MAIN" />
                    <category android:name="android.intent.category.LAUNCHER" />
                </intent-filter>
            </activity>
        </application>
    </manifest>
    ```

    **Note:** The `android:theme` attribute on the `<application>` tag specifies your app's overall default theme. The `android:theme` on the `MainActivity`'s `<activity>` tag *overrides* this for `MainActivity` specifically and is where you apply the splash screen theme. Because we used `postSplashScreenTheme` in our splash screen style, the system will automatically transition to `Theme.SnapchatSplashScreen` after the splash screen is dismissed.

### Step 6: Calling `installSplashScreen` in `MainActivity`

The final step is to initialize the splash screen within your `MainActivity`. This involves two main actions: setting a desired duration for the splash screen (optional but recommended for a consistent user experience) and calling the `installSplashScreen()` method.

**Crucially, both of these actions must be performed *before* `setContentView()` in your `MainActivity`'s `onCreate()` method.**

1.  Open your `MainActivity.kt` file.
2.  Modify the `onCreate` method as follows:

    ```kotlin
    // MainActivity.kt
    package com.example.snapchatsplashscreen // Replace with your package name

    import androidx.appcompat.app.AppCompatActivity
    import android.os.Bundle
    import androidx.core.splashscreen.SplashScreen.Companion.installSplashScreen

    class MainActivity : AppCompatActivity() {
        override fun onCreate(savedInstanceState: Bundle?) {
            // Install the splash screen BEFORE calling super.onCreate() and setContentView()
            val splashScreen = installSplashScreen()

            // Optional: Set a minimum duration for the splash screen
            // In a real app, you might use this to wait for data loading, etc.
            splashScreen.setKeepOnScreenCondition { false } // Keep showing splash until you're ready to dismiss (e.g., data loaded)
            Thread.sleep(3000) // Keep the splash screen visible for 3 seconds (3000 milliseconds)

            super.onCreate(savedInstanceState)
            setContentView(R.layout.activity_main)

            // Your other MainActivity setup code goes here
        }
    }
    ```

    *   `installSplashScreen()`: This method sets up the splash screen according to the theme defined in `themes.xml`.
    *   `Thread.sleep(3000)`: This line pauses the UI thread for 3000 milliseconds (3 seconds). While simple for demonstration, in a production app, you would typically use asynchronous operations (like loading data or initializing components) and dismiss the splash screen once those operations are complete using `splashScreen.setKeepOnScreenCondition { false }` as shown in the commented line. For now, `Thread.sleep` serves to demonstrate the duration.

## Running and Testing Your Splash Screen

With all six steps completed, you can now run your application on an emulator or a physical device.

You should observe the following:
*   Upon launching the app, the custom splash screen will appear with your specified background color and logo.
*   After the set duration (e.g., 3 seconds), the splash screen will smoothly transition to your `MainActivity`, demonstrating that the `postSplashScreenTheme` has been successfully applied.

## Important: Splash Screen Icon Sizing

As mentioned earlier, specific icon sizes are recommended to ensure your splash screen looks correct and avoids overlapping issues. The official documentation provides these guidelines:

*   **App icon with an icon background:** 240x240 DP
*   **App icon without an icon background:** 288x288 DP

Adhering to these dimensions will help maintain visual consistency and prevent unexpected layout issues on different devices.

## Conclusion

You have now successfully implemented a splash screen in your Android application using the official Kotlin API method. This modern approach simplifies the process significantly, allowing for a cleaner and more consistent user experience from the moment your app launches.