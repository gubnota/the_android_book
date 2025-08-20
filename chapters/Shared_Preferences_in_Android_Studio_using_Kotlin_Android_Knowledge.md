# Shared Preferences in Android Studio using Kotlin ｜ Android Knowledge

Welcome back! In this chapter, we will delve into the fundamental concept of storing and displaying data using Shared Preferences in Android. This marks the beginning of our Android Kotlin Advanced Series, where we will explore more complex topics such as MVVM, Room Database, API integration with Retrofit, and much more. While these topics can be tricky, our approach will involve learning each concept through practical projects.

Before we dive deep into Shared Preferences, it's worth noting that in 2023, many developers are shifting towards DataStore as a more modern and robust alternative to Shared Preferences. We will cover DataStore extensively in our Jetpack Compose series. However, understanding Shared Preferences remains crucial as it forms the bedrock for simple data storage in Android.

## What are Shared Preferences?

To understand Shared Preferences, imagine your Android phone has a small, private notebook or diary. This is a place where you can jot down little notes or settings that you want your app to remember for later. These "notes" could be anything from your favorite color, the last game level you reached, or a setting indicating whether the app should play background music.

Shared Preferences in Android function exactly like this little notebook. They provide a simple mechanism for your app to store and recall small pieces of information. Just as you'd open your diary to check what you wrote, your app can access Shared Preferences to retrieve previously saved settings or values.

The key advantage of Shared Preferences is their persistence. Even if you close the app completely or turn off your phone, the information you've stored in Shared Preferences will remain intact. Think of it as your app's own private memory, designed to remember simple data points even when the app isn't actively running. It's an efficient way for your app to maintain user preferences or application state across sessions.

## Project Overview: Simple Note Storage

To solidify our understanding, we will create a very straightforward "notes project." The goal is to demonstrate the core functionality of Shared Preferences:

1.  **User Input:** The user will type a note into an `EditText` field.
2.  **Saving Data:** Upon clicking a "Save Note" button, the text from the `EditText` will be stored in Shared Preferences.
3.  **Displaying Data:** When the user clicks a "Display Note" button, the previously saved note will be retrieved from Shared Preferences and displayed in a `TextView`.

This project offers a foundational understanding of how Shared Preferences operate. You can easily extend this basic idea, perhaps by adding a `RecyclerView` to display multiple notes, but for now, we'll focus on the core mechanism.

## Prerequisites and Project Setup

Before we dive into the Kotlin code, let's prepare our Android Studio project:

### 1. Define Colors in `colors.xml`

Open `app/src/main/res/values/colors.xml` and add a new color, for instance, a red color for accents:

```xml
<color name="red">#FF3131</color>
```

### 2. Update Themes in `themes.xml`

Navigate to `app/src/main/res/values/themes.xml`. Here, you should ensure your application's primary colors and status bar color are defined. For example:

```xml
<style name="Theme.YourAppName" parent="Theme.MaterialComponents.DayNight.NoActionBar">
    <!-- Primary brand color. -->
    <item name="colorPrimary">@color/purple_200</item>
    <item name="colorPrimaryVariant">@color/purple_700</item>
    <item name="colorOnPrimary">@color/black</item>
    <!-- Secondary brand color. -->
    <item name="colorSecondary">@color/teal_200</item>
    <item name="colorSecondaryVariant">@color/teal_700</item>
    <item name="colorOnSecondary">@color/black</item>
    <!-- Status bar color. -->
    <item name="android:statusBarColor">?attr/colorPrimaryVariant</item>
    <!-- Customize your theme here. -->
</style>
```

### 3. Enable View Binding

View Binding is a feature that allows you to more easily write code that interacts with views. It replaces `findViewById()` calls. To enable it, open your module-level `build.gradle` file (usually `app/build.gradle`) and add the following inside the `android { ... }` block:

```gradle
buildFeatures {
    viewBinding = true
}
```

After adding this, click "Sync Now" in the top right corner of Android Studio to synchronize your project with the new configuration.

### 4. Optional: Add a Background

For a more presentable look, you might consider adding a background drawable to your layout. This step is purely aesthetic and can be skipped if you prefer.

With these prerequisites out of the way, we are ready to design our user interface.

## Layout Design (`activity_main.xml`)

Now, let's structure the UI elements for our simple note application. Open `app/src/main/res/layout/activity_main.xml`. We will use a `RelativeLayout` as the parent container, with nested `LinearLayout` and other standalone views.

Here's a breakdown of the layout components:

*   **Parent `RelativeLayout`**: This will be our main container.
    *   **`LinearLayout`**: Nested inside the `RelativeLayout`, this will hold our input field and save button.
        *   **`EditText`**: For the user to type their note.
            *   **ID**: `notes_edit_text`
        *   **`Button`**: To save the note.
            *   **ID**: `save_note_button`
    *   **`Button`**: To display the saved note. This will be placed below the `LinearLayout`.
        *   **ID**: `display_note_button`
    *   **`TextView`**: Where the retrieved note will be displayed. This will be placed below the "Display Note" button.
        *   **ID**: `note_text_view`

This arrangement provides a clear flow for user interaction: input, save, and display. You can pause here and create your layout following this structure.

## Implementing Shared Preferences (`MainActivity.kt`)

With the UI designed, let's write the Kotlin code to handle the logic. Open `app/src/main/java/com/yourpackagename/yourappname/MainActivity.kt`.

Our approach will involve three main steps:

1.  **Initialize Shared Preferences**: Create an instance of Shared Preferences with a specific name and access mode.
2.  **Store Data**: Implement logic to save the `EditText` content into Shared Preferences when the "Save Note" button is clicked.
3.  **Retrieve Data**: Implement logic to fetch the saved data from Shared Preferences and display it in the `TextView` when the "Display Note" button is clicked.

Let's break down the implementation:

### 1. Setup View Binding

First, set up View Binding in your `MainActivity` to easily access your UI elements:

```kotlin
class MainActivity : AppCompatActivity() {

    private lateinit var binding: ActivityMainBinding
    // Declare SharedPreferences instance
    private lateinit var sharedPreferences: SharedPreferences

    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        binding = ActivityMainBinding.inflate(layoutInflater)
        setContentView(binding.root)

        // Initialize SharedPreferences
        sharedPreferences = getSharedPreferences("note_data", Context.MODE_PRIVATE)

        // ... rest of your code
    }
}
```

In the `onCreate` method, after inflating the layout, we initialize our `sharedPreferences` variable.

*   `getSharedPreferences("note_data", Context.MODE_PRIVATE)`: This is a crucial method.
    *   `"note_data"`: This is the name of your Shared Preferences file. All key-value pairs associated with this name will be stored in this file.
    *   `Context.MODE_PRIVATE`: This specifies the access mode. `MODE_PRIVATE` means that only your application can access this Shared Preferences file. Other applications will not be able to read or write to it, ensuring data privacy.

### 2. Saving Data to Shared Preferences

To store data, we'll attach an `OnClickListener` to the "Save Note" button:

```kotlin
// Inside onCreate, after initializing sharedPreferences
binding.saveNoteButton.setOnClickListener {
    // 1. Get input from the EditText
    val note = binding.notesEditText.text.toString()

    // 2. Get a SharedPreferences.Editor instance
    // This allows you to modify the SharedPreferences data.
    val sharedEdit = sharedPreferences.edit()

    // 3. Store the data using a key-value pair
    // putString() is used for storing String values.
    // "note" is the key, and the 'note' variable holds the actual content.
    sharedEdit.putString("note", note)

    // 4. Apply the changes
    // apply() commits the changes to the SharedPreferences file asynchronously.
    sharedEdit.apply()

    // Optional: Show a Toast message to confirm
    Toast.makeText(this, "Note stored successfully!", Toast.LENGTH_SHORT).show()

    // Optional: Clear the EditText after saving
    binding.notesEditText.text.clear()
}
```

Similar to how you'd define access modes for a SQLite database (like writable or readable), you need an "editor" to modify Shared Preferences. `sharedPreferences.edit()` provides a `SharedPreferences.Editor` instance.

*   `putString("note", note)`: This method is used to store a `String` value. `"note"` is the *key* that you will use to identify and retrieve this specific piece of information later. The `note` variable contains the actual text content from the `EditText`.
*   `apply()`: This method asynchronously commits the changes made to the `SharedPreferences.Editor` to the Shared Preferences file. It's generally preferred over `commit()` because it's non-blocking.

### 3. Retrieving Data from Shared Preferences

To retrieve the saved data and display it, we'll set up another `OnClickListener` for the "Display Note" button:

```kotlin
// Inside onCreate, after the saveNoteButton listener
binding.displayNoteButton.setOnClickListener {
    // 1. Retrieve the data using the exact key
    // getString() is used to retrieve a String value.
    // "note" is the key we used when storing the data.
    // null is the default value: if no value is associated with "note", null will be returned.
    val storedNote = sharedPreferences.getString("note", null)

    // 2. Display the retrieved note in the TextView
    binding.noteTextView.text = storedNote ?: "No note found." // Use Elvis operator for default display
}
```

*   `getString("note", null)`: This method retrieves a `String` value associated with the specified key.
    *   `"note"`: This must be the *exact same key* that was used when storing the data (`putString("note", note)`).
    *   `null`: This is a *default value*. If there is no value associated with the key `"note"` (e.g., the app is launched for the first time before anything is saved), `null` will be returned. Providing a default value is crucial to prevent `NullPointerExceptions`.
*   `binding.noteTextView.text = storedNote ?: "No note found."`: This line sets the text of our `TextView`. The Elvis operator (`?:`) is used here as a convenient way to display "No note found." if `storedNote` is `null`.

And that's it for the core coding! You've implemented the fundamental operations of Shared Preferences: initialization, saving, and retrieving data.

## Running and Verifying the App

Now, run your Android application on an emulator or a physical device.

1.  **Initial State**: You'll see the `EditText`, "Save Note" button, "Display Note" button, and an empty `TextView`.
2.  **Save a Note**: Type some text into the `EditText` (e.g., "Hello Shared Preferences!").
3.  **Click "Save Note"**: You should see a "Note stored successfully!" `Toast` message. The `EditText` will also clear.
4.  **Click "Display Note"**: The text you just saved ("Hello Shared Preferences!") should now appear in the `TextView` below the buttons.

This confirms that your app is successfully storing and retrieving data using Shared Preferences. Even if you close the app completely and reopen it, clicking "Display Note" will still show your previously saved text.

### Locating the Shared Preferences File

To truly understand how Shared Preferences work under the hood, let's locate the actual file on your device:

1.  **Run Your App**: Ensure your app is running on an emulator or a connected device.
2.  **Open Device Explorer**: In Android Studio, go to `View > Tool Windows > Device Explorer` (or `View > Tool Windows > Device File Explorer`).
3.  **Navigate to Data Directory**:
    *   Expand `data`
    *   Expand `data` again
    *   Find your project's package name (e.g., `com.yourpackagename.yourappname`). Expand it.
4.  **Access Shared Preferences Folder**: Inside your package folder, you will find a `shared_prefs` folder. Expand this.
5.  **Locate Your File**: You will see an XML file named after your Shared Preferences instance, in our case, `note_data.xml`.
6.  **View the Content**: Double-click `note_data.xml` to open it. You will see its XML structure, which contains your saved key-value pair:

    ```xml
    <?xml version='1.0' encoding='utf-8' standalone='yes' ?>
    <map>
        <string name="note">Hello Shared Preferences!</string>
    </map>
    ```

This XML file is where your `note_data` Shared Preferences are physically stored on the device. The `<string name="note">` tag shows the key (`note`) and its corresponding value (`Hello Shared Preferences!`). This direct file access confirms the persistence and storage mechanism of Shared Preferences.

## Conclusion

You have successfully learned how to implement Shared Preferences in an Android Kotlin application. You now understand:

*   **What Shared Preferences are**: A simple, persistent storage mechanism for small data.
*   **How to initialize them**: Using `getSharedPreferences()` with a name and mode.
*   **How to save data**: By obtaining an `Editor`, using `putString()` (or other `put` methods), and `apply()`ing the changes.
*   **How to retrieve data**: Using `getString()` (or other `get` methods) with the correct key and a default value.
*   **Where the data is stored**: In an XML file within your app's private data directory on the device.

This foundational knowledge of data storage is essential for any Android developer. While more complex data needs may require databases like Room or network-based storage, Shared Preferences remain an excellent choice for simple user preferences and application settings.