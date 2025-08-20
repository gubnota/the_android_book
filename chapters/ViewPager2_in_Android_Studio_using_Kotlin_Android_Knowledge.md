# ViewPager2 in Android Studio using Kotlin | Android Knowledge

## Understanding ViewPager2

ViewPager2 is a powerful UI component in Android development that enables users to navigate through a collection of pages by swiping horizontally (left or right) or vertically (up or down). It is an improved and more flexible version of its predecessor, ViewPager.

### Why ViewPager2?

ViewPager2 builds upon the robust `RecyclerView` framework, inheriting its performance benefits and flexibility. This means it's well-suited for displaying large datasets of pages efficiently, as it recycles views that are no longer visible, reducing memory consumption.

### Real-World Applications

To illustrate this concept more clearly, consider popular applications like TikTok, Instagram Reels, or YouTube Shorts. All these platforms utilize a vertical swiping mechanism to seamlessly transition between video content. ViewPager2 can be employed to create such smooth, engaging user experiences. Another excellent example is Tinder, where users swipe left or right on profiles to navigate through them.

ViewPager2 offers significant versatility, allowing developers to create pages displaying various content types, including:

*   **Text-based content:** For onboarding screens, tutorials, or multi-page articles.
*   **Images:** For image galleries or carousels.
*   **Videos:** For video feeds or short-form content.
*   **Custom views:** Combining different UI elements to create complex interactive pages.

Despite the variety in content, the fundamental steps for implementing ViewPager2 remain consistent:

1.  Adding the `ViewPager2` component in your XML layout.
2.  Creating a dedicated layout file for each individual page.
3.  Developing a custom Adapter and ViewHolder, similar to `RecyclerView`.
4.  Implementing the necessary adapter methods (`onCreateViewHolder`, `onBindViewHolder`, `getItemCount`).

For this chapter, we will focus on building a simple ViewPager2 that displays text and can be swiped horizontally (left or right).

## Project Setup

Let's begin by setting up a new Android Studio project.

1.  Open Android Studio and create a new project.
2.  Select **Empty Views Activity** as your template.
3.  Click **Next**.
4.  Name your project `ViewPagerText`.
5.  Click **Finish**.

### Optional UI Enhancements

These steps are optional but will help make your UI more visually appealing. You can skip directly to `activity_main.xml` if you prefer.

1.  **Modify `colors.xml`:**
    *   Navigate to `res/values/colors.xml`.
    *   Duplicate an existing line (e.g., `colorPrimary`) by pressing `Ctrl+D` (Windows/Linux) or `Cmd+D` (macOS).
    *   Rename the new color to `blue`.
    *   Set its hex code to `#1a90f1`.

    ```xml
    <!-- Example content -->
    <color name="purple_200">#FFBB86FC</color>
    <color name="purple_500">#FF6200EE</color>
    <color name="purple_700">#FF3700B3</color>
    <color name="teal_200">#FF03DAC5</color>
    <color name="teal_700">#FF018786</color>
    <color name="black">#FF000000</color>
    <color name="white">#FFFFFFFF</color>
    <color name="blue">#1a90f1</color> <!-- Our new color -->
    ```

2.  **Modify `themes.xml`:**
    *   Navigate to `res/values/themes.xml`.
    *   Find the line related to `android:statusBarColor` (it might be commented out). Uncomment it if necessary.
    *   Set `colorPrimary` to `@color/blue`.
    *   Duplicate the `colorPrimary` line twice.
    *   Set the `item name` for the first duplicate to `colorSecondary`.
    *   Set the `item name` for the second duplicate to `android:statusBarColor`.

    ```xml
    <!-- Example content -->
    <style name="Theme.ViewPagerText" parent="Theme.MaterialComponents.DayNight.NoActionBar">
        <!-- Primary brand color. -->
        <item name="colorPrimary">@color/blue</item>
        <item name="colorPrimaryVariant">@color/blue</item>
        <item name="colorOnPrimary">@color/white</item>
        <!-- Secondary brand color. -->
        <item name="colorSecondary">@color/blue</item>
        <item name="colorSecondaryVariant">@color/teal_700</item>
        <item name="colorOnSecondary">@color/black</item>
        <!-- Status bar color. -->
        <item name="android:statusBarColor">@color/blue</item>
        <!-- Customize your theme here. -->
    </style>
    ```

3.  **Add Background Image (Optional):**
    *   If you have a background image (e.g., `bg.png`), copy and paste it into the `res/drawable` folder.
    *   This background will remain static, while only the text content will swipe. This helps illustrate how ViewPager2 can manage dynamic content over a static background.

## XML Layouts

Next, we'll define the layouts for our main activity and the individual pages.

### `activity_main.xml`

This layout will host our `ViewPager2` component.

1.  Open `res/layout/activity_main.xml`.
2.  Replace the default `TextView` with a `ViewPager2` element.
3.  Set its `layout_width` and `layout_height` to `match_parent`.
4.  Give it an ID, e.g., `viewPager`.
5.  Optionally, set its `background` to your drawable image.

```xml
<?xml version="1.0" encoding="utf-8"?>
<androidx.constraintlayout.widget.ConstraintLayout xmlns:android="http://schemas.android.com/apk/res/android"
    xmlns:app="http://schemas.android.com/apk/res-auto"
    xmlns:tools="http://schemas.android.com/tools"
    android:layout_width="match_parent"
    android:layout_height="match_parent"
    tools:context=".MainActivity">

    <androidx.viewpager2.widget.ViewPager2
        android:id="@+id/viewPager"
        android:layout_width="match_parent"
        android:layout_height="match_parent"
        android:background="@drawable/bg" /> <!-- Assuming bg.png is in drawable -->

</androidx.constraintlayout.widget.ConstraintLayout>
```

### `page_layout.xml`

This layout defines the content that will be displayed on each individual page and swiped. Similar to how you'd create an item layout for a `RecyclerView`, you do the same for `ViewPager2`.

1.  Right-click on the `layout` folder (`res/layout`).
2.  Select **New** > **Layout Resource File**.
3.  Name it `page_layout`.
4.  Keep the root element as `LinearLayout`.
5.  Click **OK**.

Now, inside `page_layout.xml`, add the element(s) you want to make swipeable. Since we are creating a text-based ViewPager, we'll add a `TextView`. If you wanted images, you'd add an `ImageView`, or both for a more complex page.

```xml
<?xml version="1.0" encoding="utf-8"?>
<LinearLayout xmlns:android="http://schemas.android.com/apk/res/android"
    xmlns:tools="http://schemas.android.com/tools"
    android:layout_width="match_parent"
    android:layout_height="match_parent"
    android:gravity="center"
    android:orientation="vertical">

    <TextView
        android:id="@+id/pagerText"
        android:layout_width="wrap_content"
        android:layout_height="wrap_content"
        android:text="Page Text"
        android:textColor="@color/white"
        android:textSize="32sp"
        android:textStyle="bold"
        tools:text="Page 1 Content" />

</LinearLayout>
```

To make the `TextView` look more "fancy," you can add a custom font:

1.  In the Design view of `page_layout.xml`, select the `TextView`.
2.  In the Attributes panel, search for "fontFamily".
3.  Click the arrow, scroll to the last option, and select **More Fonts**.
4.  Search for "Pop-ins Regular" and click **OK**. Android Studio will add the font to your project.

## Main Activity (Kotlin Logic)

This is where we'll implement the core logic for our ViewPager2. We'll set up the adapter, define the data, and connect everything. To simplify, we'll break it down into six distinct steps.

### Overview of Steps

1.  Declare necessary variables.
2.  Create the custom ViewPager Adapter.
3.  Create the custom View Holder.
4.  Define the list of text content.
5.  Implement the three essential adapter methods.
6.  Set the adapter to the `ViewPager2` instance.

Let's proceed step-by-step.

### Step 1: Declare Variables

In your `MainActivity.kt` file, declare the `ViewPager2` and our custom `ViewPagerAdapter` variables.

```kotlin
package com.example.viewpagertext

import androidx.appcompat.app.AppCompatActivity
import android.os.Bundle
import android.view.LayoutInflater
import android.view.View
import android.view.ViewGroup
import android.widget.TextView
import androidx.recyclerview.widget.RecyclerView
import androidx.viewpager2.widget.ViewPager2

class MainActivity : AppCompatActivity() {

    private lateinit var viewPager: ViewPager2
    private lateinit var pagerAdapter: ViewPagerAdapter // Our custom adapter

    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        setContentView(R.layout.activity_main)

        // Initialize viewPager
        viewPager = findViewById(R.id.viewPager)
    }
}
```

### Step 2: Create ViewPager Adapter

Our custom adapter will extend `RecyclerView.Adapter` because `ViewPager2` is built on top of `RecyclerView`. It will take our custom `ViewHolder` as a generic type. Define this class within `MainActivity` or as a separate file. For simplicity, we'll define it as an `inner class` within `MainActivity` for now.

```kotlin
// ... inside MainActivity class
    inner class ViewPagerAdapter : RecyclerView.Adapter<ViewPagerAdapter.ViewHolder>() {
        // ... rest of adapter implementation
    }
```

### Step 3: Create View Holder

The `ViewHolder` holds the views for each individual page. It's responsible for finding and managing the UI elements within `page_layout.xml`. This will also be an `inner class` within our `ViewPagerAdapter`.

```kotlin
// ... inside ViewPagerAdapter class
        inner class ViewHolder(itemView: View) : RecyclerView.ViewHolder(itemView) {
            private val pagerText: TextView = itemView.findViewById(R.id.pagerText)

            fun bind(item: String) {
                pagerText.text = item
            }
        }
```

### Step 4: Create List of Text

Inside our `ViewPagerAdapter`, we'll define a list of strings that will serve as the content for each page. When the user swipes, they will navigate through these texts.

```kotlin
// ... inside ViewPagerAdapter class
        private val itemList = listOf(
            "Welcome to Page 1!",
            "This is Page 2, swipe left for next!",
            "You are on Page 3, swipe right to go back."
        )
```

### Step 5: Implement Adapter Methods

`RecyclerView.Adapter` requires three methods to be overridden: `onCreateViewHolder`, `onBindViewHolder`, and `getItemCount`.

```kotlin
// ... inside ViewPagerAdapter class

        override fun onCreateViewHolder(parent: ViewGroup, viewType: Int): ViewHolder {
            // Inflate the page_layout for each page
            val view = LayoutInflater.from(parent.context).inflate(R.layout.page_layout, parent, false)
            return ViewHolder(view)
        }

        override fun onBindViewHolder(holder: ViewHolder, position: Int) {
            // Get the item for the current position and bind it to the ViewHolder
            val item = itemList[position]
            holder.bind(item)
        }

        override fun getItemCount(): Int {
            // Return the total number of items in our list
            return itemList.size
        }
```

### Step 6: Set the Adapter

Finally, back in `MainActivity.kt`, after `viewPager` is initialized, create an instance of your `ViewPagerAdapter` and set it to the `ViewPager2` component.

```kotlin
// ... inside MainActivity's onCreate method, after findViewById(R.id.viewPager)

        pagerAdapter = ViewPagerAdapter() // Instantiate our custom adapter
        viewPager.adapter = pagerAdapter // Set the adapter to ViewPager2
```

Your complete `MainActivity.kt` should now look something like this:

```kotlin
package com.example.viewpagertext

import androidx.appcompat.app.AppCompatActivity
import android.os.Bundle
import android.view.LayoutInflater
import android.view.View
import android.view.ViewGroup
import android.widget.TextView
import androidx.recyclerview.widget.RecyclerView
import androidx.viewpager2.widget.ViewPager2

class MainActivity : AppCompatActivity() {

    private lateinit var viewPager: ViewPager2
    private lateinit var pagerAdapter: ViewPagerAdapter

    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        setContentView(R.layout.activity_main)

        viewPager = findViewById(R.id.viewPager)
        pagerAdapter = ViewPagerAdapter()
        viewPager.adapter = pagerAdapter
    }

    // Our custom adapter class
    inner class ViewPagerAdapter : RecyclerView.Adapter<ViewPagerAdapter.ViewHolder>() {

        private val itemList = listOf(
            "Welcome to Page 1!",
            "This is Page 2, swipe left for next!",
            "You are on Page 3, swipe right to go back."
        )

        override fun onCreateViewHolder(parent: ViewGroup, viewType: Int): ViewHolder {
            val view = LayoutInflater.from(parent.context).inflate(R.layout.page_layout, parent, false)
            return ViewHolder(view)
        }

        override fun onBindViewHolder(holder: ViewHolder, position: Int) {
            val item = itemList[position]
            holder.bind(item)
        }

        override fun getItemCount(): Int {
            return itemList.size
        }

        // Our custom ViewHolder class
        inner class ViewHolder(itemView: View) : RecyclerView.ViewHolder(itemView) {
            private val pagerText: TextView = itemView.findViewById(R.id.pagerText)

            fun bind(item: String) {
                pagerText.text = item
            }
        }
    }
}
```

## Running the App

Now, run your application on an emulator or a physical device.

You should see the first page of text. As you swipe left, the text will seamlessly transition to the next predefined text in your list, while the background image remains static. Swiping right will take you back to the previous pages. This demonstrates the core functionality of ViewPager2: enabling smooth, page-by-page navigation of dynamic content.

## Conclusion

In this chapter, we explored ViewPager2, its benefits, and how to implement a basic text-swiping functionality. By leveraging `RecyclerView.Adapter`, ViewPager2 provides a flexible and efficient way to create interactive swipable interfaces for various content types, whether it's text, images, videos, or complex custom views.