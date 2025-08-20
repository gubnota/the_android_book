# News App in Android Studio using Kotlin ｜ Part 1 - Prerequisites & XML Design

## Introduction to the News App Series

Welcome to the beginning of an exciting series where we will embark on building a comprehensive News Application using Android Studio and Kotlin. This project is quite extensive and will be broken down into approximately six parts to cover all the intricate details.

Throughout this series, we will delve into five major advanced topics, integrating them all into a single, functional project:

*   **MVVM (Model-View-ViewModel):** For a clean, testable, and maintainable architecture.
*   **Retrofit:** A type-safe HTTP client for Android and Java to consume REST APIs.
*   **Navigation Component:** To simplify navigation between different destinations in your app.
*   **Coroutines:** For asynchronous programming, making network requests and database operations non-blocking.
*   **Room Database:** An abstraction layer over SQLite to allow for more robust database access while harnessing the full power of SQLite.

It's highly recommended to revise these topics before diving deep into the project, as a foundational understanding will significantly aid your learning.

### Demo Overview

Let's take a quick glance at the application we are going to build. The project is designed to be minimal yet fully functional, focusing on core news app features:

*   **Bottom Navigation:** Featuring three primary categories: Headlines, Favorites, and Search.
*   **Headlines Section:** Displays the latest news articles, fetched in real-time from a News API.
*   **Article Web View:** Clicking on any news article seamlessly opens the full content within a web view inside the app, allowing users to scroll through the article.
*   **Favorites Functionality:** A Floating Action Button (FAB) within the article view allows users to save articles to their "Favorites" section. These saved articles are persisted using a Room Database.
*   **Swipe to Delete:** In the Favorites section, users can easily remove articles by swiping them away, with an option to undo the action.
*   **Search Functionality:** The Search section enables users to search for any keyword, fetching relevant news results.

While the user interface might appear straightforward, it involves a substantial amount of code and leverages several advanced Android development concepts.

### Technical Overview

From a technical standpoint, the app utilizes:

*   **News API:** To fetch real-time news data, which is then displayed in a `RecyclerView`.
*   **WebView:** For displaying full news articles directly within the app, avoiding external browser redirects.
*   **Room Database:** To persistently save and manage user's favorite articles.
*   **MVVM Architecture:** To ensure the project is well-organized, with clear separation of concerns among the Model, View, and ViewModel layers.
*   **Navigation Component:** To facilitate effortless navigation between different screens (fragments).

This initial part of the series will focus exclusively on setting up the project's prerequisites and designing the foundational XML layouts. The core logic and functionalities will be implemented in subsequent videos.

## Part 1: Prerequisites & XML Design

As this is the first video in the series, we will primarily focus on setting up our Android Studio project, configuring necessary dependencies, structuring our folders, and designing all the required XML layouts. Don't worry about memorizing the layout code; I'll provide all the design code. However, it's crucial to follow along step-by-step to understand the purpose and placement of each element.

### Setting up Android Studio Project

1.  Open **Android Studio**.
2.  Choose **"Empty Views Activity"** (or "Empty Activity" depending on your Studio version).
3.  Name the application **"News App"** and click **"Finish"**.

### Customizing Themes and Colors

First, let's define our app's color palette and theme:

1.  **`colors.xml`**: Navigate to `res/values/colors.xml`. Add the following two custom colors:

    ```xml
    <?xml version="1.0" encoding="utf-8"?>
    <resources>
        <!-- ... other colors ... -->
        <color name="purple">#593C8F</color>
        <color name="yellow">#FFC000</color>
    </resources>
    ```

2.  **`themes.xml`**: Open `res/values/themes.xml`. Modify the default theme to use our custom colors:

    ```xml
    <resources xmlns:tools="http://schemas.android.com/tools">
        <!-- Base application theme. -->
        <style name="Theme.NewsApp" parent="Theme.MaterialComponents.DayNight.NoActionBar">
            <!-- Primary brand color. -->
            <item name="colorPrimary">@color/purple</item>
            <item name="colorPrimaryVariant">@color/purple</item>
            <item name="colorOnPrimary">@color/white</item>
            <!-- Secondary brand color. -->
            <item name="colorSecondary">@color/yellow</item>
            <item name="colorSecondaryVariant">@color/yellow</item>
            <item name="colorOnSecondary">@color/black</item>
            <!-- Status bar color. -->
            <item name="android:statusBarColor">?attr/colorPrimaryVariant</item>
            <!-- Customize your theme here. -->
        </style>
    </resources>
    ```

3.  **Custom Theme for Active Indicator:** When using a `BottomNavigationView`, there's a concept called "active indicator" which highlights the currently selected item. By default, it's often white. We want to customize it to yellow. To do this, we need to create a custom theme for the active indicator. Add this style within your `themes.xml` file (or a separate `styles.xml` if preferred):

    ```xml
    <resources xmlns:tools="http://schemas.android.com/tools">
        <!-- ... other themes ... -->

        <style name="App.Custom.Indicator" parent="Widget.Material3.BottomNavigationView.ActiveIndicator">
            <item name="android:color">@color/yellow</item>
        </style>
    </resources>
    ```

### Adding Resources

Next, we'll add the necessary drawable resources for our bottom navigation and a custom border for the search bar.

1.  **Drawable Assets:** In the `drawable` folder (`res/drawable`), add three icon assets that will represent our bottom navigation items:
    *   `ic_headlines` (e.g., a language icon)
    *   `ic_favorites`
    *   `ic_search`

2.  **`search_border.xml`:** Create a new drawable resource file named `search_border.xml` in `res/drawable`. This will serve as the custom border for our search input field:

    ```xml
    <?xml version="1.0" encoding="utf-8"?>
    <shape xmlns:android="http://schemas.android.com/apk/res/android">
        <stroke
            android:width="2dp"
            android:color="@color/purple" />
        <corners android:radius="14dp" />
    </shape>
    ```

### Configuring Dependencies

Our project utilizes multiple advanced libraries, so we need to add their respective dependencies to our Gradle files.

1.  **`build.gradle (Project)`:** Open the project-level `build.gradle` file. Add the following plugins and classpath entries. Crucially, we'll use KSP (Kotlin Symbol Processing) instead of KAPT (Kotlin Annotation Processing Tool) for Room database, as KSP is generally faster for Kotlin code compilation.

    ```gradle
    // Top-level build file where you can add configuration options common to all sub-projects/modules.
    plugins {
        id 'com.android.application' version '8.1.0' apply false
        id 'org.jetbrains.kotlin.android' version '1.9.0' apply false
        id 'com.google.devtools.ksp' version '1.9.0-1.0.13' apply false // KSP Plugin
        id 'androidx.navigation.safeargs.kotlin' version '2.7.5' apply false // Navigation Safe Args
    }
    ```
    *Note: The versions above are examples; please use the latest stable versions compatible with your Android Studio.*

2.  **`build.gradle (Module)`:** Open the module-level `build.gradle` file (`app/build.gradle`).

    *   **Plugins:** Apply the `ksp` and `navigation-safe-args.kotlin` plugins:

        ```gradle
        plugins {
            id 'com.android.application'
            id 'org.jetbrains.kotlin.android'
            id 'com.google.devtools.ksp' // KSP plugin applied
            id 'androidx.navigation.safeargs.kotlin' // Safe args plugin
        }
        ```

    *   **Android Configuration:** Enable `viewBinding` and ensure `compileOptions` are set correctly:

        ```gradle
        android {
            // ...
            buildFeatures {
                viewBinding true
            }
            compileOptions {
                sourceCompatibility JavaVersion.VERSION_1_8
                targetCompatibility JavaVersion.VERSION_1_8
            }
            kotlinOptions {
                jvmTarget = '1.8'
            }
        }
        ```

    *   **Dependencies:** Add all the required libraries:

        ```gradle
        dependencies {
            // Default Android dependencies
            implementation 'androidx.core:core-ktx:1.12.0'
            implementation 'androidx.appcompat:appcompat:1.6.1'
            implementation 'com.google.android.material:material:1.10.0'
            implementation 'androidx.constraintlayout:constraintlayout:2.1.4'
            implementation 'androidx.navigation:navigation-fragment-ktx:2.7.5'
            implementation 'androidx.navigation:navigation-ui-ktx:2.7.5'

            // Architecture Components
            implementation 'androidx.lifecycle:lifecycle-viewmodel-ktx:2.6.2'
            implementation 'androidx.lifecycle:lifecycle-livedata-ktx:2.6.2'
            implementation 'androidx.activity:activity-ktx:1.8.1' // For ViewModel and LiveData in activities

            // Room Database
            implementation 'androidx.room:room-runtime:2.6.1'
            ksp 'androidx.room:room-compiler:2.6.1' // KSP for Room
            implementation 'androidx.room:room-ktx:2.6.1' // Kotlin Extensions for Room (Coroutines support)

            // Coroutines
            implementation 'org.jetbrains.kotlinx:kotlinx-coroutines-core:1.7.1'
            implementation 'org.jetbrains.kotlinx:kotlinx-coroutines-android:1.7.1'

            // Retrofit (Networking)
            implementation 'com.squareup.retrofit2:retrofit:2.9.0'
            implementation 'com.squareup.retrofit2:converter-gson:2.9.0' // For JSON parsing

            // Glide (Image Loading)
            implementation 'com.github.bumptech.glide:glide:4.16.0'
            ksp 'com.github.bumptech.glide:compiler:4.16.0' // KSP for Glide

            // For local unit tests
            testImplementation 'junit:junit:4.13.2'
            androidTestImplementation 'androidx.test.ext:junit:1.1.5'
            androidTestImplementation 'androidx.test.espresso:espresso-core:3.5.1'
        }
        ```

    After adding all dependencies, click **"Sync Now"** in the notification bar. If you encounter any issues, double-check your Gradle and Kotlin plugin versions for compatibility.

### Structuring the Project

A well-structured project is easier to manage and scale. We'll set up our package structure and create the initial fragments.

1.  **Bottom Navigation Menu:**
    *   Create a new directory named `menu` inside `res` (Right-click `res` -> New -> Android Resource Directory -> Resource type: `menu`).
    *   Inside the `menu` directory, create a new menu resource file named `bottom_navigation_menu.xml`.
    *   Define three items for our bottom navigation:

        ```xml
        <?xml version="1.0" encoding="utf-8"?>
        <menu xmlns:android="http://schemas.android.com/apk/res/android">

            <item
                android:id="@+id/headlinesFragment"
                android:icon="@drawable/ic_headlines"
                android:title="Headlines" />

            <item
                android:id="@+id/favoritesFragment"
                android:icon="@drawable/ic_favorites"
                android:title="Favorites" />

            <item
                android:id="@+id/searchFragment"
                android:icon="@drawable/ic_search"
                android:title="Search" />

        </menu>
        ```

2.  **Packages and Fragments:**
    *   **Rename `MainActivity`:** It's good practice to give more descriptive names. Rename `MainActivity.kt` to `NewsActivity.kt`.
        *   **Important:** Always use **Refactor -> Rename** (Shift + F6) when renaming files or variables in Android Studio. This ensures all references throughout the project are updated automatically, preventing errors. Don't forget to rename its corresponding layout file (`activity_main.xml` to `activity_news.xml`) as well.
    *   **Create Packages:** Inside your main package (e.g., `com.example.newsapp`), create the following sub-packages:
        *   `adapters`: For `RecyclerView` adapters.
        *   `api`: For Retrofit-related classes.
        *   `db`: For Room database classes.
        *   `models`: For data classes (e.g., News Article, Source).
        *   `repository`: For data access logic.
        *   `util`: For utility classes and constants.
        *   `ui`: For UI-related classes (Activities, ViewModels, Fragments).
    *   **Move `NewsActivity`:** Drag and drop `NewsActivity.kt` into the `ui` package.
    *   **Create `fragments` Package:** Inside the `ui` package, create another sub-package named `fragments`.
    *   **Create Fragments:** Inside the `fragments` package, create four new "Fragment (Blank)" classes:
        *   `ArticleFragment`
        *   `FavoriteFragment`
        *   `SearchFragment`
        *   `HeadlinesFragment`
    *   For now, you can quickly remove any boilerplate code (e.g., `onCreateView`'s default `return inflater.inflate(...)`) from these newly created fragments as we will define our layouts explicitly.

### Setting Permissions

To fetch news from the internet, our app needs internet access permissions.

1.  **`AndroidManifest.xml`:** Open `app/src/main/AndroidManifest.xml`. Add the following permissions right after the `<manifest>` tag:

    ```xml
    <?xml version="1.0" encoding="utf-8"?>
    <manifest xmlns:android="http://schemas.android.com/apk/res/android"
        xmlns:tools="http://schemas.android.com/tools">

        <uses-permission android:name="android.permission.ACCESS_NETWORK_STATE" />
        <uses-permission android:name="android.permission.INTERNET" />

        <application
            <!-- ... -->
        </application>

    </manifest>
    ```

### Designing XML Layouts

Now, let's design the user interfaces for our fragments and the main activity. Remember to keep track of the `id`s for each element, as they will be crucial when we write the Kotlin code.

1.  **`fragment_article.xml`:** This layout will display the full news article using a `WebView` and a `FloatingActionButton` to save to favorites.

    ```xml
    <?xml version="1.0" encoding="utf-8"?>
    <RelativeLayout xmlns:android="http://schemas.android.com/apk/res/android"
        xmlns:app="http://schemas.android.com/apk/res-auto"
        android:layout_width="match_parent"
        android:layout_height="match_parent">

        <WebView
            android:id="@+id/webView"
            android:layout_width="match_parent"
            android:layout_height="match_parent" />

        <com.google.android.material.floatingactionbutton.FloatingActionButton
            android:id="@+id/fab"
            android:layout_width="wrap_content"
            android:layout_height="wrap_content"
            android:layout_alignParentEnd="true"
            android:layout_alignParentBottom="true"
            android:layout_margin="16dp"
            android:clickable="true"
            android:focusable="true"
            android:src="@drawable/ic_favorites"
            app:backgroundTint="@color/purple"
            app:tint="@color/white" />

    </RelativeLayout>
    ```

2.  **`fragment_favorites.xml`:** Displays the list of saved favorite articles.

    ```xml
    <?xml version="1.0" encoding="utf-8"?>
    <LinearLayout xmlns:android="http://schemas.android.com/apk/res/android"
        android:layout_width="match_parent"
        android:layout_height="match_parent"
        android:orientation="vertical">

        <TextView
            android:id="@+id/tvFavoriteTitle"
            android:layout_width="match_parent"
            android:layout_height="wrap_content"
            android:layout_marginStart="16dp"
            android:layout_marginTop="16dp"
            android:text="Favorites"
            android:textColor="@color/purple"
            android:textSize="32sp"
            android:textStyle="bold"
            android:fontFamily="@font/poppins_bold" /> <!-- Ensure you add Poppins font! -->

        <androidx.recyclerview.widget.RecyclerView
            android:id="@+id/rvFavorites"
            android:layout_width="match_parent"
            android:layout_height="match_parent"
            android:clipToPadding="false"
            android:paddingBottom="50dp" />

    </LinearLayout>
    ```
    *   **Adding Fonts:** If you don't have the "Poppins" font, right-click the `TextView` in Design view -> Attributes pane -> search for "fontFamily" -> scroll to "More Fonts" -> search for "Poppins Regular" and select it. This will create a `font` directory and add the font.

3.  **`item_error.xml`:** A reusable layout to display error messages, particularly for internet connectivity issues.

    ```xml
    <?xml version="1.0" encoding="utf-8"?>
    <LinearLayout xmlns:android="http://schemas.android.com/apk/res/android"
        android:id="@+id/itemErrorLayout"
        android:layout_width="match_parent"
        android:layout_height="wrap_content"
        android:gravity="center"
        android:orientation="vertical"
        android:padding="16dp">

        <TextView
            android:id="@+id/tvError"
            android:layout_width="wrap_content"
            android:layout_height="wrap_content"
            android:text="No Internet Connection!"
            android:textAlignment="center"
            android:textColor="@android:color/holo_red_dark"
            android:textSize="18sp"
            android:textStyle="bold" />

        <Button
            android:id="@+id/btnRetry"
            android:layout_width="wrap_content"
            android:layout_height="wrap_content"
            android:layout_marginTop="8dp"
            android:backgroundTint="@color/purple"
            android:text="Retry"
            android:textColor="@color/white" />

    </LinearLayout>
    ```

4.  **`fragment_headlines.xml`:** Displays the latest news articles using a `RecyclerView`. Includes error layout and a progress bar for pagination.

    ```xml
    <?xml version="1.0" encoding="utf-8"?>
    <RelativeLayout xmlns:android="http://schemas.android.com/apk/res/android"
        android:layout_width="match_parent"
        android:layout_height="match_parent">

        <TextView
            android:id="@+id/tvHeadlinesTitle"
            android:layout_width="match_parent"
            android:layout_height="wrap_content"
            android:layout_marginStart="16dp"
            android:layout_marginTop="16dp"
            android:text="Headlines"
            android:textColor="@color/purple"
            android:textSize="32sp"
            android:textStyle="bold"
            android:fontFamily="@font/poppins_bold" />

        <androidx.recyclerview.widget.RecyclerView
            android:id="@+id/rvHeadlines"
            android:layout_width="match_parent"
            android:layout_height="match_parent"
            android:layout_below="@id/tvHeadlinesTitle"
            android:clipToPadding="false"
            android:paddingBottom="50dp" />

        <include
            android:id="@+id/itemError"
            layout="@layout/item_error"
            android:layout_width="match_parent"
            android:layout_height="wrap_content"
            android:layout_centerInParent="true"
            android:visibility="gone" />

        <ProgressBar
            android:id="@+id/paginationProgressBar"
            style="?attr/progressBarStyle"
            android:layout_width="wrap_content"
            android:layout_height="wrap_content"
            android:layout_alignParentBottom="true"
            android:layout_centerHorizontal="true"
            android:visibility="gone" />

    </RelativeLayout>
    ```

5.  **`fragment_search.xml`:** Provides a search bar and displays search results in a `RecyclerView`.

    ```xml
    <?xml version="1.0" encoding="utf-8"?>
    <RelativeLayout xmlns:android="http://schemas.android.com/apk/res/android"
        android:layout_width="match_parent"
        android:layout_height="match_parent">

        <TextView
            android:id="@+id/tvSearchTitle"
            android:layout_width="match_parent"
            android:layout_height="wrap_content"
            android:layout_marginStart="16dp"
            android:layout_marginTop="16dp"
            android:text="Search"
            android:textColor="@color/purple"
            android:textSize="32sp"
            android:textStyle="bold"
            android:fontFamily="@font/poppins_bold" />

        <EditText
            android:id="@+id/etSearch"
            android:layout_width="match_parent"
            android:layout_height="wrap_content"
            android:layout_below="@id/tvSearchTitle"
            android:layout_marginStart="16dp"
            android:layout_marginTop="8dp"
            android:layout_marginEnd="16dp"
            android:background="@drawable/search_border"
            android:hint="Search any news..."
            android:inputType="text"
            android:padding="12dp" />

        <androidx.recyclerview.widget.RecyclerView
            android:id="@+id/rvSearchNews"
            android:layout_width="match_parent"
            android:layout_height="match_parent"
            android:layout_below="@id/etSearch"
            android:clipToPadding="false"
            android:paddingBottom="50dp" />

        <include
            android:id="@+id/itemError"
            layout="@layout/item_error"
            android:layout_width="match_parent"
            android:layout_height="wrap_content"
            android:layout_centerInParent="true"
            android:visibility="gone" />

        <ProgressBar
            android:id="@+id/paginationProgressBar"
            style="?attr/progressBarStyle"
            android:layout_width="wrap_content"
            android:layout_height="wrap_content"
            android:layout_alignParentBottom="true"
            android:layout_centerHorizontal="true"
            android:visibility="gone" />

    </RelativeLayout>
    ```

6.  **`item_news.xml`:** This layout defines how each individual news article will appear within the `RecyclerView` (not the full article view).

    ```xml
    <?xml version="1.0" encoding="utf-8"?>
    <androidx.cardview.widget.CardView xmlns:android="http://schemas.android.com/apk/res/android"
        xmlns:app="http://schemas.android.com/apk/res-auto"
        android:layout_width="match_parent"
        android:layout_height="wrap_content"
        android:layout_margin="8dp"
        app:cardCornerRadius="8dp"
        app:cardElevation="4dp">

        <LinearLayout
            android:layout_width="match_parent"
            android:layout_height="wrap_content"
            android:orientation="vertical">

            <ImageView
                android:id="@+id/ivArticleImage"
                android:layout_width="match_parent"
                android:layout_height="200dp"
                android:scaleType="centerCrop"
                android:src="@drawable/ic_launcher_background" />

            <TextView
                android:id="@+id/tvSource"
                android:layout_width="wrap_content"
                android:layout_height="wrap_content"
                android:layout_marginStart="8dp"
                android:layout_marginTop="4dp"
                android:text="SOURCE"
                android:textColor="@android:color/darker_gray"
                android:textSize="12sp" />

            <TextView
                android:id="@+id/tvTitle"
                android:layout_width="match_parent"
                android:layout_height="wrap_content"
                android:layout_marginStart="8dp"
                android:layout_marginTop="4dp"
                android:layout_marginEnd="8dp"
                android:maxLines="3"
                android:ellipsize="end"
                android:text="TITLE"
                android:textColor="@android:color/black"
                android:textSize="16sp"
                android:textStyle="bold" />

            <TextView
                android:id="@+id/tvDescription"
                android:layout_width="match_parent"
                android:layout_height="wrap_content"
                android:layout_marginStart="8dp"
                android:layout_marginTop="4dp"
                android:layout_marginEnd="8dp"
                android:maxLines="2"
                android:ellipsize="end"
                android:text="DESCRIPTION"
                android:textColor="@android:color/darker_gray"
                android:textSize="14sp" />

            <TextView
                android:id="@+id/tvPublishedAt"
                android:layout_width="wrap_content"
                android:layout_height="wrap_content"
                android:layout_marginStart="8dp"
                android:layout_marginTop="4dp"
                android:layout_marginBottom="8dp"
                android:text="PUBLISHED AT"
                android:textColor="@android:color/darker_gray"
                android:textSize="12sp" />

        </LinearLayout>

    </androidx.cardview.widget.CardView>
    ```

7.  **`activity_news.xml`:** This is our main activity layout, which hosts the `FragmentContainerView` (our `NavHostFragment`) and the `BottomNavigationView`.

    ```xml
    <?xml version="1.0" encoding="utf-8"?>
    <RelativeLayout xmlns:android="http://schemas.android.com/apk/res/android"
        xmlns:app="http://schemas.android.com/apk/res-auto"
        xmlns:tools="http://schemas.android.com/tools"
        android:layout_width="match_parent"
        android:layout_height="match_parent"
        tools:context=".ui.NewsActivity">

        <FrameLayout
            android:id="@+id/flFragment"
            android:layout_width="match_parent"
            android:layout_height="match_parent"
            android:layout_above="@+id/bottomNavigationView">

            <androidx.fragment.app.FragmentContainerView
                android:id="@+id/newsNavHostFragment"
                android:name="androidx.navigation.fragment.NavHostFragment"
                android:layout_width="match_parent"
                android:layout_height="match_parent"
                app:defaultNavHost="true"
                app:navGraph="@navigation/news_nav_graph" />

        </FrameLayout>

        <com.google.android.material.bottomnavigation.BottomNavigationView
            android:id="@+id/bottomNavigationView"
            android:layout_width="match_parent"
            android:layout_height="wrap_content"
            android:layout_alignParentBottom="true"
            android:background="?android:attr/windowBackground"
            app:menu="@menu/bottom_navigation_menu"
            app:itemActiveIndicatorStyle="@style/App.Custom.Indicator"
            app:labelVisibilityMode="labeled" />

    </RelativeLayout>
    ```
    *   Note the `app:navGraph` attribute; it will initially show an error because we haven't created the navigation graph yet, but we'll do that next.
    *   The `app:itemActiveIndicatorStyle` is where our custom yellow indicator theme is applied.

### Navigation Graph Setup

The Navigation Component requires a navigation graph to define how users can navigate through the app's fragments.

1.  **Create Navigation Directory:**
    *   Right-click `res` -> New -> Android Resource Directory -> Resource type: `navigation`.
2.  **Create `news_nav_graph.xml`:**
    *   Inside the `navigation` directory, create a new "Navigation Resource File" named `news_nav_graph.xml`.
3.  **Define Destinations and Actions:**
    *   Drag and drop each of your four fragments (`HeadlinesFragment`, `FavoriteFragment`, `SearchFragment`, `ArticleFragment`) from the "Project" pane onto the graph editor.
    *   Set the **Start Destination** (the entry point of your app) to `headlinesFragment` (click on it and then click the green house icon in the top left of its node).
    *   Define the navigation flows (actions):
        *   From `headlinesFragment` to `articleFragment`
        *   From `favoriteFragment` to `articleFragment`
        *   From `searchFragment` to `articleFragment`
    *   To create an action, drag an arrow from the source fragment's node to the destination fragment's node.

    Your `news_nav_graph.xml` will look something like this in code view:

    ```xml
    <?xml version="1.0" encoding="utf-8"?>
    <navigation xmlns:android="http://schemas.android.com/apk/res/android"
        xmlns:app="http://schemas.android.com/apk/res-auto"
        xmlns:tools="http://schemas.android.com/tools"
        android:id="@+id/news_nav_graph"
        app:startDestination="@id/headlinesFragment">

        <fragment
            android:id="@+id/headlinesFragment"
            android:name="com.example.newsapp.ui.fragments.HeadlinesFragment"
            android:label="fragment_headlines"
            tools:layout="@layout/fragment_headlines">
            <action
                android:id="@+id/action_headlinesFragment_to_articleFragment"
                app:destination="@id/articleFragment" />
        </fragment>
        <fragment
            android:id="@+id/favoritesFragment"
            android:name="com.example.newsapp.ui.fragments.FavoriteFragment"
            android:label="fragment_favorite"
            tools:layout="@layout/fragment_favorites">
            <action
                android:id="@+id/action_favoritesFragment_to_articleFragment"
                app:destination="@id/articleFragment" />
        </fragment>
        <fragment
            android:id="@+id/searchFragment"
            android:name="com.example.newsapp.ui.fragments.SearchFragment"
            android:label="fragment_search"
            tools:layout="@layout/fragment_search">
            <action
                android:id="@+id/action_searchFragment_to_articleFragment"
                app:destination="@id/articleFragment" />
        </fragment>
        <fragment
            android:id="@+id/articleFragment"
            android:name="com.example.newsapp.ui.fragments.ArticleFragment"
            android:label="fragment_article"
            tools:layout="@layout/fragment_article" />
    </navigation>
    ```
    *   The `articleFragment` will eventually receive data (the article itself) via arguments. We will define these arguments later when we implement the logic for passing data.

### News API Key

To fetch real-time news, we need access to a News API. An API key is a unique identifier that grants your application permission to access the API's data. It's crucial to keep this key private and secure.

For this project, we will use **News API** (`newsapi.org`). It's free, easy to integrate, and widely used. While other options like GNews exist, News API offers good customization options for filtering news by country, language, publishers, and more.

**How to Get Your News API Key:**

1.  Go to `newsapi.org`.
2.  Click on **"Get API Key"**.
3.  Fill in the registration details: Name, Email, Password.
4.  Select **"I'm an individual"**.
5.  Submit the form.
6.  Your API key will be provided on the screen immediately and also sent to your registered email address.

Make sure to copy and save your API key securely. We will integrate this key into our network calls later in the series.

## Conclusion

Congratulations! All the foundational prerequisites for our News App project are now complete. We have set up our project structure, configured essential dependencies, designed our application's visual elements, and established the navigation flow.

In the upcoming videos, we will dive into the core logic, implementing the MVVM architecture, integrating Retrofit for network calls, handling data with Room Database, and leveraging Coroutines for efficient background operations. This is where the real development begins!

Stay tuned for the next part of the series where we will start bringing our News App to life. For more updates and community interaction, consider following us on Instagram or joining our Telegram group (links will be in the video description). If you're new to the channel, please subscribe for more Android development content. See you in the next video!