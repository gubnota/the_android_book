# Notes App - Store Data in SQLite Database in Android Studio using Kotlin ｜ CRUD Part 1

Welcome to the first part of our Notes app series, where we'll embark on creating a fully functional Android application capable of managing notes using SQLite Database. This chapter focuses on the foundational aspect: creating and storing data (the 'Create' part of CRUD - Create, Read, Update, Delete). By the end, you'll have a Notes app that can save user-inputted data locally on the device.

## 1. Project Overview & Functionality Preview

This series will guide you through building a comprehensive Notes app. In this initial chapter, we'll set up the project, design the user interface for adding notes, and implement the core logic for saving data into an SQLite database.

Here's a quick look at what we're building:
*   **Main Screen:** Displays all existing notes (this will be covered in the next chapter).
*   **Add Note Screen:** Accessed via a Floating Action Button, allowing users to input a title and content for a new note.
*   **Saving Notes:** Upon clicking 'Save', the note is stored in a local SQLite database, and the user is redirected to the main screen.
*   **Local Storage:** Unlike online databases, SQLite stores data directly within your device's files, ensuring data persistence without relying on external services.

## 2. Setting Up Your Android Studio Project

Let's begin by creating a new Android Studio project and configuring the necessary prerequisites.

### 2.1 Create a New Project

1.  Open Android Studio.
2.  Select **New Project**.
3.  Choose the **Empty Views Activity** template.
4.  Name your project: `NotesSQLite`
5.  Click **Finish**.

### 2.2 Prerequisite Configurations

We'll make a few essential changes to our project files.

#### 2.2.1 `colors.xml`

Add a custom color that we'll use for our app's theme and UI elements.

1.  Navigate to `res/values/colors.xml`.
2.  Duplicate an existing color line (e.g., using `Ctrl+D` or `Cmd+D`).
3.  Modify the duplicated line to define an `orange` color:

    ```xml
    <!-- res/values/colors.xml -->
    <color name="orange">#ed5f1e</color>
    ```

#### 2.2.2 `themes.xml`

Update the app's theme to use our newly defined orange color.

1.  Navigate to `res/values/themes.xml`.
2.  Locate the `colorPrimary` item and change its value to `@color/orange`.
3.  Duplicate this line and create `colorPrimaryVariant` and `android:statusBarColor` using `@color/orange`.

    ```xml
    <!-- res/values/themes.xml -->
    <style name="Theme.NotesSQLite" parent="Theme.MaterialComponents.DayNight.NoActionBar">
        <!-- Primary brand color. -->
        <item name="colorPrimary">@color/orange</item>
        <item name="colorPrimaryVariant">@color/orange</item>
        <item name="colorOnPrimary">@color/white</item>
        <!-- Secondary brand color. -->
        <item name="colorSecondary">@color/teal_200</item>
        <item name="colorSecondaryVariant">@color/teal_700</item>
        <item name="colorOnSecondary">@color/black</item>
        <!-- Status bar color. -->
        <item name="android:statusBarColor">?attr/colorPrimaryVariant</item>
        <!-- Customize your theme here. -->
    </style>
    ```

#### 2.2.3 `build.gradle` (Module: app)

Enable View Binding to easily access UI components without `findViewById()`.

1.  Open `build.gradle` (Module: app).
2.  Inside the `android { ... }` block, add the following `buildFeatures` section:

    ```gradle
    // build.gradle (Module: app)
    android {
        // ... other configurations
        buildFeatures {
            viewBinding true
        }
    }
    ```

3.  Click **Sync Now** to apply the changes.

## 3. Designing the User Interface

Our app will feature two main screens: the `MainActivity` which will eventually display notes, and `AddNodeActivity` for creating new notes.

### 3.1 Vector Assets

We'll use vector assets for our UI icons.

1.  Right-click on the `drawable` folder in the Project pane.
2.  Select **New** > **Vector Asset**.
3.  Click on **Clip Art** and search for `add`. Select the 'Add' icon and click **Next** then **Finish**.
4.  Repeat the process for `done`.

### 3.2 Custom Drawable for EditText Border

To make our EditText fields visually appealing, we'll create a custom drawable with an orange border.

1.  Right-click on the `drawable` folder.
2.  Select **New** > **Drawable Resource File**.
3.  Name it `orange_border`.
4.  Set the **Root element** to `shape`.
5.  Open `orange_border.xml` and add the following XML:

    ```xml
    <!-- res/drawable/orange_border.xml -->
    <?xml version="1.0" encoding="utf-8"?>
    <shape xmlns:android="http://schemas.android.com/apk/res/android"
        android:shape="rectangle">
        <stroke
            android:width="1dp"
            android:color="@color/orange" />
        <corners android:radius="8dp" />
    </shape>
    ```

### 3.3 `activity_main.xml`

For `MainActivity`, we'll initially add just a Floating Action Button (FAB) that will lead to the `AddNodeActivity`. The note display (RecyclerView) will be added later.

1.  Open `res/layout/activity_main.xml`.
2.  Ensure the root layout is `RelativeLayout`.
3.  Add the `FloatingActionButton`:

    ```xml
    <!-- res/layout/activity_main.xml -->
    <?xml version="1.0" encoding="utf-8"?>
    <RelativeLayout xmlns:android="http://schemas.android.com/apk/res/android"
        xmlns:app="http://schemas.android.com/apk/res-auto"
        xmlns:tools="http://schemas.android.com/tools"
        android:layout_width="match_parent"
        android:layout_height="match_parent"
        tools:context=".MainActivity">

        <!-- Other UI elements for displaying notes will go here later -->

        <com.google.android.material.floatingactionbutton.FloatingActionButton
            android:id="@+id/addButton"
            android:layout_width="wrap_content"
            android:layout_height="wrap_content"
            android:layout_alignParentEnd="true"
            android:layout_alignParentBottom="true"
            android:layout_marginEnd="16dp"
            android:layout_marginBottom="16dp"
            android:clickable="true"
            android:focusable="true"
            android:src="@drawable/ic_add"
            app:backgroundTint="@color/orange"
            app:tint="@color/white" />

    </RelativeLayout>
    ```

### 3.4 `AddNodeActivity.kt` and `activity_add_node.xml`

We need a new Activity for adding notes.

#### 3.4.1 Create `AddNodeActivity`

1.  Right-click on your project's package name (e.g., `com.example.notesqlite`).
2.  Select **New** > **Activity** > **Empty Views Activity**.
3.  Name it `AddNodeActivity`. Click **Finish**.

#### 3.4.2 `activity_add_node.xml`

This layout will contain a heading, a save button (image view), and two EditText fields for the note's title and content. We'll also add a custom font.

1.  Open `res/layout/activity_add_node.xml`.
2.  Ensure the root layout is `RelativeLayout`.
3.  **Add Font Family (Poppins):**
    *   In the Design view, select any `TextView`.
    *   In the Attributes pane, find `fontFamily`. Click **More Fonts...**.
    *   Search for `Poppins Regular`. Select it and click **Add font to project**.
4.  Implement the layout:

    ```xml
    <!-- res/layout/activity_add_node.xml -->
    <?xml version="1.0" encoding="utf-8"?>
    <RelativeLayout xmlns:android="http://schemas.android.com/apk/res/android"
        xmlns:app="http://schemas.android.com/apk/res-auto"
        xmlns:tools="http://schemas.android.com/tools"
        android:layout_width="match_parent"
        android:layout_height="match_parent"
        android:padding="16dp"
        tools:context=".AddNodeActivity">

        <TextView
            android:id="@+id/addNoteHeading"
            android:layout_width="wrap_content"
            android:layout_height="wrap_content"
            android:layout_alignParentStart="true"
            android:layout_alignParentTop="true"
            android:fontFamily="@font/poppins_regular"
            android:text="Add Note"
            android:textColor="@color/orange"
            android:textSize="24sp"
            android:textStyle="bold" />

        <ImageView
            android:id="@+id/saveButton"
            android:layout_width="wrap_content"
            android:layout_height="wrap_content"
            android:layout_alignParentEnd="true"
            android:layout_alignTop="@id/addNoteHeading"
            android:layout_marginEnd="5dp"
            android:src="@drawable/ic_done"
            app:tint="@color/orange" />

        <EditText
            android:id="@+id/titleEditText"
            android:layout_width="match_parent"
            android:layout_height="50dp"
            android:layout_below="@id/addNoteHeading"
            android:layout_marginTop="16dp"
            android:background="@drawable/orange_border"
            android:fontFamily="@font/poppins_regular"
            android:hint="Title"
            android:maxLines="1"
            android:padding="12dp"
            android:textSize="20sp" />

        <EditText
            android:id="@+id/contentEditText"
            android:layout_width="match_parent"
            android:layout_height="match_parent"
            android:layout_below="@id/titleEditText"
            android:layout_marginTop="12dp"
            android:background="@drawable/orange_border"
            android:fontFamily="@font/poppins_regular"
            android:gravity="top"
            android:hint="Enter the description"
            android:padding="12dp"
            android:textSize="18sp" />

    </RelativeLayout>
    ```

## 4. Core Logic: Data Model and Database Helper

Now, let's dive into the Kotlin logic for handling our notes data and the SQLite database.

### 4.1 Data Class: `Note.kt`

A data class is a simple way to represent the structure of our notes data.

1.  Right-click on your project's package name.
2.  Select **New** > **Kotlin Class/File**.
3.  Name it `Note` and choose **Data class**.
4.  Define the properties:

    ```kotlin
    // com.example.notesqlite/Note.kt
    package com.example.notesqlite

    data class Note(val id: Int, val title: String, val content: String)
    ```

    *   `id`: A unique integer identifier for each note. This will be automatically generated by SQLite.
    *   `title`: The note's title (String).
    *   `content`: The note's detailed description (String).

### 4.2 Database Helper: `NoteDatabaseHelper.kt`

This class will manage our SQLite database, including creating the table and handling data insertion.

1.  Right-click on your project's package name.
2.  Select **New** > **Kotlin Class/File**.
3.  Name it `NoteDatabaseHelper` and choose **Class**.

#### 4.2.1 Constants

We'll define constants for our database name, version, table name, and column names within a `companion object`.

```kotlin
// com.example.notesqlite/NoteDatabaseHelper.kt
package com.example.notesqlite

import android.content.ContentValues
import android.content.Context
import android.database.sqlite.SQLiteDatabase
import android.database.sqlite.SQLiteOpenHelper

class NoteDatabaseHelper(context: Context) : SQLiteOpenHelper(context, DATABASE_NAME, null, DATABASE_VERSION) {

    companion object {
        private const val DATABASE_NAME = "notesapp.db"
        private const val DATABASE_VERSION = 1
        private const val TABLE_NAME = "allnotes"
        private const val COLUMN_ID = "id"
        private const val COLUMN_TITLE = "title"
        private const val COLUMN_CONTENT = "content"
    }

    // ... methods to be added below
}
```

**Important Note:** Notice that `DATABASE_VERSION` is defined as an `Int` (number) without double quotes. This is crucial; putting numbers in quotes makes them strings, which can cause runtime errors in database operations.

#### 4.2.2 `onCreate` and `onUpgrade` Methods

These are essential methods of `SQLiteOpenHelper`.

*   `onCreate`: Called when the database is created for the first time. We'll define our table creation query here.
*   `onUpgrade`: Called when the database needs to be upgraded (e.g., when `DATABASE_VERSION` is incremented). For simplicity, we'll drop the existing table and recreate it.

```kotlin
// Part of NoteDatabaseHelper.kt
// ... (constants above)

override fun onCreate(db: SQLiteDatabase?) {
    val createTableQuery = "CREATE TABLE $TABLE_NAME (" +
            "$COLUMN_ID INTEGER PRIMARY KEY AUTOINCREMENT," +
            "$COLUMN_TITLE TEXT," +
            "$COLUMN_CONTENT TEXT" +
            ")"
    db?.execSQL(createTableQuery)
}

override fun onUpgrade(db: SQLiteDatabase?, oldVersion: Int, newVersion: Int) {
    val dropTableQuery = "DROP TABLE IF EXISTS $TABLE_NAME"
    db?.execSQL(dropTableQuery)
    onCreate(db) // Recreate the table
}

// ... insertNote method to be added below
```

*   `CREATE TABLE`: Creates a new table named `allnotes`.
*   `INTEGER PRIMARY KEY AUTOINCREMENT`: Sets the `id` column as a unique primary key that automatically increments for new entries.
*   `TEXT`: Specifies that `title` and `content` columns will store text data.
*   `DROP TABLE IF EXISTS`: Removes the table if it already exists, preventing duplicate tables during upgrades.

#### 4.2.3 `insertNote` Function

This function will handle inserting a `Note` object into our database.

```kotlin
// Part of NoteDatabaseHelper.kt
// ... (onCreate, onUpgrade above)

fun insertNote(note: Note) {
    val db = writableDatabase // Get a writable database instance
    val values = ContentValues().apply {
        put(COLUMN_TITLE, note.title)
        put(COLUMN_CONTENT, note.content)
    }
    db.insert(TABLE_NAME, null, values) // Insert data into the table
    db.close() // Close the database connection
}
```

*   `writableDatabase`: Provides an `SQLiteDatabase` instance that allows for writing operations.
*   `ContentValues`: A class used to store a set of values that the database can process. We map column names (keys) to their corresponding data (values).
*   `db.insert()`: This method inserts a new row into the specified table.
    *   First argument: `TABLE_NAME` (e.g., "allnodes").
    *   Second argument: `nullColumnHack`. We set it to `null` because we don't want to insert an empty row.
    *   Third argument: `values` (our `ContentValues` object containing the note's title and content).
*   `db.close()`: It's good practice to close the database connection after operations to release resources.

## 5. Connecting UI to Logic

With our database helper ready, let's connect it to our `MainActivity` and `AddNodeActivity`.

### 5.1 `MainActivity.kt`

We'll set up the View Binding and define the `OnClickListener` for the Floating Action Button.

```kotlin
// com.example.notesqlite/MainActivity.kt
package com.example.notesqlite

import android.content.Intent
import android.os.Bundle
import androidx.appcompat.app.AppCompatActivity
import com.example.notesqlite.databinding.ActivityMainBinding

class MainActivity : AppCompatActivity() {

    private lateinit var binding: ActivityMainBinding

    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        binding = ActivityMainBinding.inflate(layoutInflater)
        setContentView(binding.root)

        // Set OnClickListener for the Add Note button
        binding.addButton.setOnClickListener {
            val intent = Intent(this, AddNodeActivity::class.java)
            startActivity(intent)
        }
    }
}
```

### 5.2 `AddNodeActivity.kt`

This is where the user's input will be processed and saved into the database.

```kotlin
// com.example.notesqlite/AddNodeActivity.kt
package com.example.notesqlite

import android.os.Bundle
import android.widget.Toast
import androidx.appcompat.app.AppCompatActivity
import com.example.notesqlite.databinding.ActivityAddNodeBinding

class AddNodeActivity : AppCompatActivity() {

    private lateinit var binding: ActivityAddNodeBinding
    private lateinit var db: NoteDatabaseHelper

    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        binding = ActivityAddNodeBinding.inflate(layoutInflater)
        setContentView(binding.root)

        db = NoteDatabaseHelper(this) // Initialize the database helper

        binding.saveButton.setOnClickListener {
            val title = binding.titleEditText.text.toString()
            val content = binding.contentEditText.text.toString()

            // Create a Note object. ID is 0 as it's auto-generated by SQLite.
            val note = Note(0, title, content)
            db.insertNote(note) // Insert the note into the database

            finish() // Close the AddNodeActivity, returning to MainActivity
            Toast.makeText(this, "Note Saved", Toast.LENGTH_SHORT).show()
        }
    }
}
```

*   `db = NoteDatabaseHelper(this)`: Initializes our database helper.
*   `binding.saveButton.setOnClickListener`: Sets up the listener for the save icon.
*   `binding.titleEditText.text.toString()`: Retrieves the text entered by the user in the title field.
*   `Note(0, title, content)`: Creates a new `Note` object. We pass `0` for the `id` because SQLite will automatically assign a unique ID thanks to `AUTOINCREMENT`.
*   `db.insertNote(note)`: Calls the function we defined in `NoteDatabaseHelper` to save the note.
*   `finish()`: Closes the current `AddNodeActivity`, sending the user back to the `MainActivity`.
*   `Toast.makeText(...)`: Displays a brief message to the user confirming the note has been saved.

## 6. Running the App and Verifying Data

At this point, you can run the application. You'll see the main screen, click the add button, enter a title and content, and save the note. While you won't see the note displayed on the main screen yet (that's for the next chapter!), the data is successfully stored in your device's local database.

### 6.1 Accessing the SQLite Database

To verify that your data is indeed stored, you can access the SQLite database file.

There are two primary ways:

1.  **Database Inspector (Android Studio):** A built-in tool that allows you to inspect databases directly within Android Studio. As of recent Android Studio versions, this is the recommended approach.
2.  **External SQLite Database Browser Software:** Useful if you prefer a dedicated tool or encounter issues with Database Inspector. You'll need to download the database file from your device and open it.

Let's use the second method for demonstration, as it directly shows the database file.

#### 6.1.1 Download the Database File

1.  **Ensure your app is running** on an emulator or a physical device.
2.  In Android Studio, open **Device File Explorer** (View > Tool Windows > Device File Explorer).
3.  Navigate through the file system:
    *   `data`
    *   `data` (again)
    *   Find your project's package name (e.g., `com.example.notesqlite`).
    *   `databases`
    *   You should find your database file, named `notesapp.db`.
4.  Right-click on `notesapp.db` and select **Save As...** (or **Download**) to save it to your computer.

#### 6.1.2 Inspect Data with SQLite Database Browser

1.  Download and install a free SQLite database browser software (e.g., DB Browser for SQLite).
2.  Open the software.
3.  Click **Open Database** and select the `notesapp.db` file you downloaded.
4.  Go to the **Browse Data** tab.
5.  From the "Table" dropdown, select `allnodes`.

You should now see all your inserted notes, with their `id`, `title`, and `content` displayed in the table. This confirms that your data is successfully being stored!

## 7. What's Next?

Congratulations! You've successfully implemented the core functionality for storing data in an Android Notes app using SQLite. In the next video, we will learn how to display this stored data on the main screen using a `RecyclerView`. Stay tuned!