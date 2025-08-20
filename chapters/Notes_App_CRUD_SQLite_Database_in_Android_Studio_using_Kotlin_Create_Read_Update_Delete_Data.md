# Notes App - CRUD SQLite Database in Android Studio using Kotlin ｜ Create Read Update Update Delete Data

This chapter guides you through building a comprehensive Notes application for Android, demonstrating the fundamental Create, Read, Update, and Delete (CRUD) operations using a local SQLite database with Kotlin. Unlike online databases such as Firebase, SQLite stores data directly on the user's device, providing a self-contained and offline-capable solution.

## Introduction to the Notes App Series

This series focuses on developing a fully functional Notes app. We will cover:
*   **Creating** new notes.
*   **Displaying** existing notes.
*   **Updating** notes.
*   **Deleting** notes.

The primary data storage mechanism will be SQLite, a lightweight, embedded relational database system. While more advanced local storage solutions like Room Database are available and will be covered in future series, understanding direct SQLite implementation provides a foundational knowledge of database interaction in Android.

Let's preview the application's core functionality:
*   All existing notes will be displayed on the main screen.
*   A floating action button will navigate to an "Add Note" screen.
*   Users can input a title and content for a new note, then save it. The saved note will immediately appear on the main screen.
*   Each note entry will feature "Edit" and "Delete" options.
*   Clicking "Edit" will open an "Update Note" screen, pre-filled with the selected note's data, allowing for modifications.
*   Clicking "Delete" will remove the note from the display and the database.

By the end of this chapter, you'll have a complete CRUD notes application and understand how to inspect your SQLite database files.

## Part 1: Setting up the Project and Creating Data (Create Operation)

The first step in our journey is to set up the Android project and implement the functionality to add new notes to our SQLite database.

### 1.1 Project Setup

Begin by creating a new Android project in Android Studio:
*   Choose **Empty Views Activity**.
*   Name the project: `NotesSQLite`.
*   Click **Finish**.

Next, we'll configure some prerequisites:

*   **Colors Resource (`colors.xml`):**
    Duplicate an existing color line and define a new `orange` color:
    ```xml
    <!-- Example entry -->
    <color name="orange">#ed5f1e</color>
    ```

*   **Themes (`themes.xml`):**
    Modify your theme to use the new `orange` color for primary and status bar elements:
    ```xml
    <!-- Example entries within your <style> tag -->
    <item name="colorPrimary">@color/orange</item>
    <item name="colorPrimaryVariant">@color/orange</item>
    <item name="android:statusBarColor">@color/orange</item>
    ```

*   **View Binding Configuration (`build.gradle (Module: app)`):**
    Enable View Binding for easier interaction with UI elements. Add the following inside the `android` block:
    ```gradle
    android {
        // ...
        buildFeatures {
            viewBinding = true
        }
    }
    ```
    After adding, **Sync Now** to apply the changes.

*   **Vector Assets:**
    We will use vector assets for icons instead of background images.
    Right-click on `drawable` folder > **New** > **Vector Asset**.
    *   Search for and add the `add` icon.
    *   Search for and add the `done` icon.

*   **Custom Drawable for EditText Border (`orange_border.xml`):**
    Create a new drawable resource file for a custom EditText border.
    Right-click on `drawable` folder > **New** > **Drawable Resource File**.
    *   Name: `orange_border`
    *   Root element: `shape`
    Define the shape as a rectangle with an orange stroke and rounded corners:
    ```xml
    <!-- Example content for drawable/orange_border.xml -->
    <shape xmlns:android="http://schemas.android.com/apk/res/android"
        android:shape="rectangle">
        <stroke
            android:width="1dp"
            android:color="@color/orange" />
        <corners android:radius="8dp" />
    </shape>
    ```

*   **New Activity for Adding Notes (`AddNoteActivity.kt`):**
    Right-click on your project's package name > **New** > **Activity** > **Empty Views Activity**.
    *   Name: `AddNoteActivity`.

### 1.2 Designing the User Interface

We will design two main layouts for this part: `activity_main.xml` for the initial screen and `activity_add_note.xml` for adding new notes.

*   **`activity_main.xml`:**
    This layout will primarily contain a `FloatingActionButton` that, when clicked, navigates the user to the `AddNoteActivity`. In later parts, this screen will also display the list of notes.
    ```xml
    <!-- Example structure, adjust IDs and attributes as needed -->
    <RelativeLayout xmlns:android="http://schemas.android.com/apk/res/android"
        android:layout_width="match_parent"
        android:layout_height="match_parent">

        <!-- Other content will go here later, for now just the FAB -->

        <com.google.android.material.floatingactionbutton.FloatingActionButton
            android:id="@+id/addButton"
            android:layout_width="wrap_content"
            android:layout_height="wrap_content"
            android:layout_alignParentEnd="true"
            android:layout_alignParentBottom="true"
            android:layout_margin="16dp"
            android:src="@drawable/ic_add"
            android:backgroundTint="@color/orange"
            android:contentDescription="Add New Note" />

    </RelativeLayout>
    ```

*   **`activity_add_note.xml`:**
    This layout features a heading, a save button, and two `EditText` fields for the note's title and content.
    *   Use a `RelativeLayout` as the parent.
    *   Add a `TextView` for the heading (`add_note_heading`).
    *   Add an `ImageView` for the save button (`save_button`) with the `ic_done` icon, positioned next to the heading. Change its color to `orange`.
    *   Below the heading/save button, add an `EditText` for the title (`title_edit_text`). Apply the `orange_border` drawable as its background. Limit it to a single line.
    *   Add another `EditText` for the content (`content_edit_text`). Apply the `orange_border` and set its height to `match_parent` to allow for multi-line input.
    *   **Font Family:** Set the `fontFamily` of the `TextView` and `EditText` elements to `poppins_regular` (import from "More Fonts" if not available).

### 1.3 Data Model (`Node.kt`)

Before interacting with the database, we need a data model to represent our notes. Create a Kotlin data class named `Node.kt`. This class will define the structure of a single note.

*   Right-click on your package > **New** > **Kotlin Class/File**.
*   Name: `Node`.
*   Kind: `Data class`.

```kotlin
// Example content for Node.kt
data class Node(val id: Int, val title: String, val content: String)
```
*   `id`: An integer representing a unique identifier for each note. This will typically be auto-generated by SQLite.
*   `title`: A string for the note's title.
*   `content`: A string for the note's main content.

### 1.4 SQLite Database Helper (`NotesDatabaseHelper.kt`)

This is the core component for interacting with our SQLite database. Create a new Kotlin class named `NotesDatabaseHelper.kt`.

*   Right-click on your package > **New** > **Kotlin Class/File`.
*   Name: `NotesDatabaseHelper`.

This class will extend `SQLiteOpenHelper` and handle database creation, upgrades, and fundamental CRUD operations.

#### Key Components:

1.  **Constants (`companion object`):** Define constants for database name, version, table name, and column names.
    ```kotlin
    // Inside NotesDatabaseHelper.kt
    companion object {
        private const val DATABASE_NAME = "notesapp.db"
        private const val DATABASE_VERSION = 1
        private const val TABLE_NAME = "allnotes"
        private const val COLUMN_ID = "id"
        private const val COLUMN_TITLE = "title"
        private const val COLUMN_CONTENT = "content"
    }
    ```

2.  **Constructor:** Extend `SQLiteOpenHelper`, passing the context and constants.
    ```kotlin
    // Inside NotesDatabaseHelper.kt
    import android.content.Context
    import android.database.sqlite.SQLiteDatabase
    import android.database.sqlite.SQLiteOpenHelper
    import android.content.ContentValues

    class NotesDatabaseHelper(context: Context) :
        SQLiteOpenHelper(context, DATABASE_NAME, null, DATABASE_VERSION) {
        // ...
    }
    ```
    *   `null` for `cursorFactory` means we use the default cursor factory.

3.  **`onCreate(db: SQLiteDatabase?)`:** This method is called when the database is created for the first time. We define the `CREATE TABLE` SQL query here.
    ```kotlin
    // Inside NotesDatabaseHelper.kt
    override fun onCreate(db: SQLiteDatabase?) {
        val createTableQuery = "CREATE TABLE $TABLE_NAME (" +
                "$COLUMN_ID INTEGER PRIMARY KEY AUTOINCREMENT, " +
                "$COLUMN_TITLE TEXT, " +
                "$COLUMN_CONTENT TEXT)"
        db?.execSQL(createTableQuery)
    }
    ```
    *   `INTEGER PRIMARY KEY AUTOINCREMENT`: The `id` column will be a unique integer that automatically increments with each new row.

4.  **`onUpgrade(db: SQLiteDatabase?, oldVersion: Int, newVersion: Int)`:** This method is called when the database version changes. It's crucial for managing schema changes. For simplicity, we'll drop the existing table and recreate it.
    ```kotlin
    // Inside NotesDatabaseHelper.kt
    override fun onUpgrade(db: SQLiteDatabase?, oldVersion: Int, newVersion: Int) {
        val dropTableQuery = "DROP TABLE IF EXISTS $TABLE_NAME"
        db?.execSQL(dropTableQuery)
        onCreate(db)
    }
    ```

5.  **`insertNode(note: Node)`:** This function handles inserting a `Node` object into the database.
    ```kotlin
    // Inside NotesDatabaseHelper.kt
    fun insertNode(note: Node) {
        val db = writableDatabase // Get a writable database instance
        val values = ContentValues().apply {
            put(COLUMN_TITLE, note.title)
            put(COLUMN_CONTENT, note.content)
        }
        db.insert(TABLE_NAME, null, values) // Insert data
        db.close() // Close the database connection
    }
    ```
    *   `writableDatabase`: Provides an instance of `SQLiteDatabase` for writing data.
    *   `ContentValues`: A class used to store a set of values that a `ContentResolver` can process. It's like a hash map for database values.
    *   `db.insert(tableName, nullColumnHack, values)`: Inserts a new row. `nullColumnHack` is `null` here because we don't want to insert empty rows.
    *   `db.close()`: It's important to close the database connection after operations.

### 1.5 Connecting to `AddNoteActivity.kt`

Now, we'll implement the logic in `AddNoteActivity` to use the `NotesDatabaseHelper` and save notes.

1.  **Binding and Database Helper Initialization:**
    ```kotlin
    // Inside AddNoteActivity.kt
    import androidx.appcompat.app.AppCompatActivity
    import android.os.Bundle
    import android.widget.Toast
    import com.example.notessqlite.databinding.ActivityAddNoteBinding // Adjust package name
    // Assuming Node and NotesDatabaseHelper are in the same package
    // import com.example.notessqlite.Node
    // import com.example.notessqlite.NotesDatabaseHelper

    class AddNoteActivity : AppCompatActivity() {

        private lateinit var binding: ActivityAddNoteBinding
        private lateinit var db: NotesDatabaseHelper

        override fun onCreate(savedInstanceState: Bundle?) {
            super.onCreate(savedInstanceState)
            binding = ActivityAddNoteBinding.inflate(layoutInflater)
            setContentView(binding.root)

            db = NotesDatabaseHelper(this) // Initialize the database helper
            // ...
        }
    }
    ```

2.  **Save Button Click Listener:**
    Set up a `OnClickListener` for the `saveButton` to retrieve user input and insert it into the database.
    ```kotlin
    // Inside onCreate() in AddNoteActivity.kt
    binding.saveButton.setOnClickListener {
        val title = binding.titleEditText.text.toString()
        val content = binding.contentEditText.text.toString()
        val note = Node(0, title, content) // ID is 0, SQLite will auto-generate

        db.insertNode(note) // Insert the note into the database
        finish() // Close AddNoteActivity, returning to MainActivity
        Toast.makeText(this, "Note Saved", Toast.LENGTH_SHORT).show()
    }
    ```
    *   `finish()`: Closes the current activity, effectively navigating back to the previous activity (`MainActivity`).
    *   `Toast.makeText()`: Provides brief feedback to the user.

### 1.6 Connecting to `MainActivity.kt`

For this part, `MainActivity` simply handles the navigation to `AddNoteActivity`.

1.  **Binding Setup:**
    ```kotlin
    // Inside MainActivity.kt
    import androidx.appcompat.app.AppCompatActivity
    import android.os.Bundle
    import android.content.Intent
    import com.example.notessqlite.databinding.ActivityMainBinding // Adjust package name

    class MainActivity : AppCompatActivity() {

        private lateinit var binding: ActivityMainBinding

        override fun onCreate(savedInstanceState: Bundle?) {
            super.onCreate(savedInstanceState)
            binding = ActivityMainBinding.inflate(layoutInflater)
            setContentView(binding.root)

            // ...
        }
    }
    ```

2.  **Add Button Click Listener:**
    Set an `OnClickListener` for the `addButton` (Floating Action Button) to start `AddNoteActivity`.
    ```kotlin
    // Inside onCreate() in MainActivity.kt
    binding.addButton.setOnClickListener {
        val intent = Intent(this, AddNoteActivity::class.java)
        startActivity(intent)
    }
    ```

### 1.7 Accessing the SQLite Database File

After running the app and saving a note, you can verify that data is being stored by accessing the SQLite database file directly.

1.  **Ensure Device is Running:** Your emulator or physical device must be running the app.
2.  **Open Device File Explorer:** In Android Studio, navigate to **View** > **Tool Windows** > **Device File Explorer**.
3.  **Locate Database File:**
    *   Navigate to `data` > `data` > `your.project.package.name` (e.g., `com.example.notessqlite`) > `databases`.
    *   You should find your database file, typically named `nodesapp.db`.
4.  **Download the Database:** Right-click on `nodesapp.db` and select **Save As...** to download it to your computer.
5.  **Use SQLite Browser Software:** Open the downloaded `.db` file using a third-party SQLite browser tool (e.g., "DB Browser for SQLite").
    *   In the software, go to "Browse Data" and select your `allnotes` table.
    *   You should see columns for `id`, `title`, and `content`, with your saved note data populated.

## Part 2: Displaying Data (Read Operation)

Now that we can create and save notes, the next step is to display them on the `MainActivity` screen using a `RecyclerView`.

### 2.1 Updating Layouts

We need to modify `activity_main.xml` to include a `RecyclerView` and create a new layout file, `note_item.xml`, to define how each individual note will look in the list.

*   **`activity_main.xml`:**
    Add a `TextView` for the "Notes Heading" and a `RecyclerView` to display the notes. Position the `RecyclerView` below the heading. The `FloatingActionButton` will remain at the bottom.
    ```xml
    <!-- Example structure, replacing previous content -->
    <RelativeLayout xmlns:android="http://schemas.android.com/apk/res/android"
        android:layout_width="match_parent"
        android:layout_height="match_parent"
        xmlns:app="http://schemas.android.com/apk/res-auto">

        <TextView
            android:id="@+id/notesHeading"
            android:layout_width="wrap_content"
            android:layout_height="wrap_content"
            android:layout_alignParentTop="true"
            android:layout_marginStart="16dp"
            android:layout_marginTop="16dp"
            android:text="Notes"
            android:textSize="24sp"
            android:textStyle="bold"
            android:fontFamily="@font/poppins_regular" />

        <androidx.recyclerview.widget.RecyclerView
            android:id="@+id/notesRecyclerView"
            android:layout_width="match_parent"
            android:layout_height="match_parent"
            android:layout_below="@id/notesHeading"
            android:layout_marginTop="8dp"
            android:padding="8dp" />

        <com.google.android.material.floatingactionbutton.FloatingActionButton
            android:id="@+id/addButton"
            android:layout_width="wrap_content"
            android:layout_height="wrap_content"
            android:layout_alignParentEnd="true"
            android:layout_alignParentBottom="true"
            android:layout_margin="16dp"
            android:src="@drawable/ic_add"
            android:backgroundTint="@color/orange"
            app:tint="@color/white"
            android:contentDescription="Add New Note" />

    </RelativeLayout>
    ```

*   **`note_item.xml`:**
    This layout defines the visual structure of a single note within the `RecyclerView`. We'll use a `CardView` to give it a distinct, elevated appearance.
    Right-click on `layout` folder > **New** > **Layout Resource File**.
    *   Name: `note_item`
    *   Root element: `CardView`
    Inside the `CardView`, add a `LinearLayout` and then a `RelativeLayout`. Within the `RelativeLayout`, place `TextView`s for the `title_text_view` and `content_text_view`.
    ```xml
    <!-- Example content for layout/note_item.xml -->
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
            android:orientation="vertical"
            android:padding="16dp">

            <RelativeLayout
                android:layout_width="match_parent"
                android:layout_height="wrap_content">

                <TextView
                    android:id="@+id/titleTextView"
                    android:layout_width="wrap_content"
                    android:layout_height="wrap_content"
                    android:text="Note Title"
                    android:textSize="18sp"
                    android:textStyle="bold"
                    android:textColor="@color/orange"
                    android:fontFamily="@font/poppins_regular" />

            </RelativeLayout>

            <TextView
                android:id="@+id/contentTextView"
                android:layout_width="match_parent"
                android:layout_height="wrap_content"
                android:layout_marginTop="4dp"
                android:maxLines="3"
                android:ellipsize="end"
                android:text="Note content goes here..."
                android:fontFamily="@font/poppins_regular" />

        </LinearLayout>
    </androidx.cardview.widget.CardView>
    ```

### 2.2 Database Helper (`NotesDatabaseHelper.kt` - Read Logic)

We need a function in `NotesDatabaseHelper` to retrieve all notes from the database.

*   **`getAllNodes()` Function:**
    ```kotlin
    // Inside NotesDatabaseHelper.kt
    import android.database.Cursor
    // ... other imports

    fun getAllNodes(): List<Node> {
        val notesList = mutableListOf<Node>() // Mutable list to hold retrieved notes
        val db = readableDatabase // Get a readable database instance
        val query = "SELECT * FROM $TABLE_NAME"
        val cursor = db.rawQuery(query, null) // Execute the query and get a Cursor

        while (cursor.moveToNext()) { // Iterate through rows
            val id = cursor.getInt(cursor.getColumnIndexOrThrow(COLUMN_ID))
            val title = cursor.getString(cursor.getColumnIndexOrThrow(COLUMN_TITLE))
            val content = cursor.getString(cursor.getColumnIndexOrThrow(COLUMN_CONTENT))

            val note = Node(id, title, content)
            notesList.add(note)
        }
        cursor.close() // Close the cursor
        db.close() // Close the database connection
        return notesList
    }
    ```
    *   `readableDatabase`: Provides an instance of `SQLiteDatabase` for reading data.
    *   `rawQuery()`: Executes a raw SQL query.
    *   `Cursor`: An interface that provides random read-write access to the result set returned by a database query.
    *   `cursor.moveToNext()`: Moves the cursor to the next row, returning `true` if there are more rows, `false` otherwise.
    *   `getColumnIndexOrThrow()`: Retrieves the zero-based index for the given column name.
    *   `getInt()`, `getString()`: Retrieve data from the current row based on column index.

### 2.3 Adapter (`NotesAdapter.kt`)

The `RecyclerView` requires an `Adapter` to bind data to the item layout. Create a new Kotlin class named `NotesAdapter.kt`.

*   Right-click on your package > **New** > **Kotlin Class/File`.
*   Name: `NotesAdapter`.

This adapter will extend `RecyclerView.Adapter` and manage how `Node` objects are displayed.

#### Key Components:

1.  **Class Definition:**
    ```kotlin
    // Inside NotesAdapter.kt
    import android.content.Context
    import android.view.LayoutInflater
    import android.view.View
    import android.view.ViewGroup
    import android.widget.TextView
    import androidx.recyclerview.widget.RecyclerView
    import com.example.notessqlite.R // Adjust package name for R

    class NotesAdapter(private var notes: List<Node>, private val context: Context) :
        RecyclerView.Adapter<NotesAdapter.NoteViewHolder>() {

        // ...
    }
    ```

2.  **`NoteViewHolder` Inner Class:** This class holds the view elements for a single `note_item.xml`.
    ```kotlin
    // Inside NotesAdapter.kt
    inner class NoteViewHolder(itemView: View) : RecyclerView.ViewHolder(itemView) {
        val titleTextView: TextView = itemView.findViewById(R.id.titleTextView)
        val contentTextView: TextView = itemView.findViewById(R.id.contentTextView)
    }
    ```

3.  **`onCreateViewHolder(parent: ViewGroup, viewType: Int)`:** Inflates the `note_item.xml` layout and creates a `NoteViewHolder`.
    ```kotlin
    // Inside NotesAdapter.kt
    override fun onCreateViewHolder(parent: ViewGroup, viewType: Int): NoteViewHolder {
        val view = LayoutInflater.from(parent.context).inflate(R.layout.note_item, parent, false)
        return NoteViewHolder(view)
    }
    ```

4.  **`onBindViewHolder(holder: NoteViewHolder, position: Int)`:** Binds data from the `notes` list to the `NoteViewHolder`'s views.
    ```kotlin
    // Inside NotesAdapter.kt
    override fun onBindViewHolder(holder: NoteViewHolder, position: Int) {
        val note = notes[position]
        holder.titleTextView.text = note.title
        holder.contentTextView.text = note.content
    }
    ```

5.  **`getItemCount()`:** Returns the total number of items in the `notes` list.
    ```kotlin
    // Inside NotesAdapter.kt
    override fun getItemCount(): Int = notes.size
    ```

6.  **`refreshData(newNotes: List<Node>)`:** A helper function to update the adapter's data and notify the `RecyclerView` of changes, ensuring the display is always up-to-date.
    ```kotlin
    // Inside NotesAdapter.kt
    fun refreshData(newNotes: List<Node>) {
        notes = newNotes
        notifyDataSetChanged() // Notify RecyclerView to re-draw its items
    }
    ```

### 2.4 Connecting to `MainActivity.kt`

Finally, we integrate the `NotesAdapter` and `NotesDatabaseHelper` into `MainActivity` to display the notes.

1.  **Database Helper and Adapter Initialization:**
    Declare and initialize instances of `NotesDatabaseHelper` and `NotesAdapter`.
    ```kotlin
    // Inside MainActivity.kt
    import androidx.recyclerview.widget.LinearLayoutManager // Add this import
    // ... other imports for Node and NotesDatabaseHelper

    class MainActivity : AppCompatActivity() {

        private lateinit var binding: ActivityMainBinding
        private lateinit var db: NotesDatabaseHelper
        private lateinit var notesAdapter: NotesAdapter

        override fun onCreate(savedInstanceState: Bundle?) {
            super.onCreate(savedInstanceState)
            binding = ActivityMainBinding.inflate(layoutInflater)
            setContentView(binding.root)

            db = NotesDatabaseHelper(this) // Initialize database helper
            notesAdapter = NotesAdapter(db.getAllNodes(), this) // Initialize adapter with initial data
            // ...
        }
    ```

2.  **RecyclerView Setup:**
    Set the `LayoutManager` and `Adapter` for the `notesRecyclerView`. A `LinearLayoutManager` will display items in a vertical list.
    ```kotlin
    // Inside onCreate() in MainActivity.kt
    binding.notesRecyclerView.layoutManager = LinearLayoutManager(this)
    binding.notesRecyclerView.adapter = notesAdapter
    ```

3.  **`onResume()` for Data Refresh:**
    To ensure the list of notes is always fresh (e.g., after returning from `AddNoteActivity` or `UpdateNoteActivity`), we'll call `refreshData()` in the `onResume()` lifecycle method.
    ```kotlin
    // Inside MainActivity.kt
    override fun onResume() {
        super.onResume()
        notesAdapter.refreshData(db.getAllNodes()) // Refresh the list every time activity resumes
    }
    ```
    The `onResume()` method is called when the activity is brought to the foreground, making it an ideal place to update dynamic content.

Now, when you run the app, you should see any notes you've previously added, and new notes will appear immediately after saving.

## Part 3: Updating Data (Update Operation)

With notes being created and displayed, the next logical step is to allow users to modify existing notes. This involves adding an "Edit" option to each note item and creating a dedicated activity for updating notes.

### 3.1 Prerequisites

*   **Vector Asset for Edit Icon:**
    Right-click on `drawable` folder > **New** > **Vector Asset**.
    *   Search for and add the `edit` icon.

*   **New Activity for Updating Notes (`UpdateNoteActivity.kt`):**
    Right-click on your project's package name > **New** > **Activity** > **Empty Views Activity**.
    *   Name: `UpdateNoteActivity`.

### 3.2 Updating Layouts

We will modify `note_item.xml` to include an "Edit" button and design `activity_update_note.xml` for the update screen.

*   **`note_item.xml`:**
    Add an `ImageView` with the `edit` icon. Position it within the `RelativeLayout` in `note_item.xml`, typically to the right of the title.
    ```xml
    <!-- Example structure inside the RelativeLayout in note_item.xml -->
    <RelativeLayout
        android:layout_width="match_parent"
        android:layout_height="wrap_content">

        <TextView
            android:id="@+id/titleTextView"
            android:layout_width="wrap_content"
            android:layout_height="wrap_content"
            android:layout_alignParentStart="true"
            android:layout_toStartOf="@+id/updateButton"
            android:text="Note Title"
            android:textSize="18sp"
            android:textStyle="bold"
            android:textColor="@color/orange"
            android:fontFamily="@font/poppins_regular" />

        <ImageView
            android:id="@+id/updateButton"
            android:layout_width="24dp"
            android:layout_height="24dp"
            android:layout_alignParentEnd="true"
            android:src="@drawable/ic_edit"
            android:layout_marginStart="8dp"
            app:tint="@color/orange"
            android:contentDescription="Edit Note" />

    </RelativeLayout>
    ```

*   **`activity_update_note.xml`:**
    The design for this activity will be very similar to `activity_add_note.xml`, but with different IDs to avoid conflicts and signify its purpose. It will have a heading, a save button (for updating), and `EditText` fields pre-filled with the note's existing data.
    *   You can copy the content of `activity_add_note.xml` and paste it into `activity_update_note.xml`.
    *   Update the `TextView` ID to `editNoteHeading` and its text to "Edit Note".
    *   Update the `ImageView` (save button) ID to `updateSaveButton`.
    *   Update the `title_edit_text` ID to `updateTitleEditText`.
    *   Update the `content_edit_text` ID to `updateContentEditText`.

### 3.3 Database Helper (`NotesDatabaseHelper.kt` - Update Logic)

We need two new functions in `NotesDatabaseHelper`: one to retrieve a single note by its ID (to pre-fill the update screen) and another to perform the update operation.

*   **`getNodeById(noteId: Int)` Function:**
    ```kotlin
    // Inside NotesDatabaseHelper.kt
    fun getNodeById(noteId: Int): Node {
        val db = readableDatabase
        val query = "SELECT * FROM $TABLE_NAME WHERE $COLUMN_ID = $noteId"
        val cursor = db.rawQuery(query, null)
        cursor.moveToFirst() // Move to the first (and only) result

        val id = cursor.getInt(cursor.getColumnIndexOrThrow(COLUMN_ID))
        val title = cursor.getString(cursor.getColumnIndexOrThrow(COLUMN_TITLE))
        val content = cursor.getString(cursor.getColumnIndexOrThrow(COLUMN_CONTENT))

        cursor.close()
        db.close()
        return Node(id, title, content)
    }
    ```

*   **`updateNode(note: Node)` Function:**
    ```kotlin
    // Inside NotesDatabaseHelper.kt
    fun updateNode(note: Node): Int {
        val db = writableDatabase
        val values = ContentValues().apply {
            put(COLUMN_TITLE, note.title)
            put(COLUMN_CONTENT, note.content)
        }
        val whereClause = "$COLUMN_ID = ?"
        val whereArgs = arrayOf(note.id.toString()) // Convert ID to string for array

        val rowsAffected = db.update(TABLE_NAME, values, whereClause, whereArgs)
        db.close()
        return rowsAffected
    }
    ```
    *   `db.update(tableName, values, whereClause, whereArgs)`: Updates rows in the table. `whereClause` specifies which rows to update, and `whereArgs` provides the values for placeholders (`?`) in the `whereClause`. It returns the number of rows affected.

### 3.4 Adapter (`NotesAdapter.kt` - Update Intent)

We'll add an `OnClickListener` to the `updateButton` (edit icon) in `NoteViewHolder` to launch `UpdateNoteActivity` and pass the selected note's ID.

1.  **Initialize `updateButton`:**
    ```kotlin
    // Inside NoteViewHolder in NotesAdapter.kt
    import android.widget.ImageView // Add this import

    inner class NoteViewHolder(itemView: View) : RecyclerView.ViewHolder(itemView) {
        val titleTextView: TextView = itemView.findViewById(R.id.titleTextView)
        val contentTextView: TextView = itemView.findViewById(R.id.contentTextView)
        val updateButton: ImageView = itemView.findViewById(R.id.updateButton) // Initialize the new button
    }
    ```

2.  **Set OnClickListener:**
    ```kotlin
    // Inside onBindViewHolder in NotesAdapter.kt
    import android.content.Intent // Add this import

    override fun onBindViewHolder(holder: NoteViewHolder, position: Int) {
        val note = notes[position]
        holder.titleTextView.text = note.title
        holder.contentTextView.text = note.content

        holder.updateButton.setOnClickListener {
            val intent = Intent(holder.itemView.context, UpdateNoteActivity::class.java).apply {
                putExtra("note_id", note.id) // Pass the ID of the note to be updated
            }
            holder.itemView.context.startActivity(intent)
        }
    }
    ```
    *   `putExtra("note_id", note.id)`: Attaches the note's ID as an extra to the Intent, which can then be retrieved in `UpdateNoteActivity`.

### 3.5 Connecting to `UpdateNoteActivity.kt`

This activity will handle retrieving the note data, allowing user modifications, and updating the database.

1.  **Binding and Database Helper Initialization:**
    ```kotlin
    // Inside UpdateNoteActivity.kt
    import androidx.appcompat.app.AppCompatActivity
    import android.os.Bundle
    import android.widget.Toast
    import com.example.notessqlite.databinding.ActivityUpdateNoteBinding // Adjust package name
    // ... other imports for Node and NotesDatabaseHelper

    class UpdateNoteActivity : AppCompatActivity() {

        private lateinit var binding: ActivityUpdateNoteBinding
        private lateinit var db: NotesDatabaseHelper
        private var noteId: Int = -1 // To store the ID of the note being updated

        override fun onCreate(savedInstanceState: Bundle?) {
            super.onCreate(savedInstanceState)
            binding = ActivityUpdateNoteBinding.inflate(layoutInflater)
            setContentView(binding.root)

            db = NotesDatabaseHelper(this)

            // Retrieve the note ID passed from NotesAdapter
            noteId = intent.getIntExtra("note_id", -1)
            if (noteId == -1) {
                finish() // If no ID is passed, close activity
                return
            }

            // Fetch the existing note data and populate the EditTexts
            val note = db.getNodeById(noteId)
            binding.updateTitleEditText.setText(note.title)
            binding.updateContentEditText.setText(note.content)

            // ...
        }
    }
    ```

2.  **Update Save Button Click Listener:**
    Set up an `OnClickListener` for the `updateSaveButton` to get the modified data and update the note in the database.
    ```kotlin
    // Inside onCreate() in UpdateNoteActivity.kt
    binding.updateSaveButton.setOnClickListener {
        val newTitle = binding.updateTitleEditText.text.toString()
        val newContent = binding.updateContentEditText.text.toString()
        val updatedNote = Node(noteId, newTitle, newContent) // Create a new Node object with updated data and original ID
        db.updateNode(updatedNote) // Update the note in the database

        finish() // Close UpdateNoteActivity, returning to MainActivity
        Toast.makeText(this, "Note Updated", Toast.LENGTH_SHORT).show()
    }
    ```

Now, when you run the app, you can click the edit icon on any note, modify its content on the update screen, and save the changes, which will be reflected on the main `RecyclerView`.

## Part 4: Deleting Data (Delete Operation)

The final CRUD operation is deleting notes. We'll add a delete option to each note item and implement the corresponding database logic.

### 4.1 Prerequisites

*   **Vector Asset for Delete Icon:**
    Right-click on `drawable` folder > **New** > **Vector Asset**.
    *   Search for and add the `delete` icon.

### 4.2 Updating Layouts

We will modify `note_item.xml` to include a "Delete" button alongside the "Edit" button.

*   **`note_item.xml`:**
    Add another `ImageView` with the `delete` icon. Position it within the same `RelativeLayout` in `note_item.xml`, typically to the right of the `updateButton`.
    ```xml
    <!-- Example structure inside the RelativeLayout in note_item.xml -->
    <RelativeLayout
        android:layout_width="match_parent"
        android:layout_height="wrap_content">

        <TextView
            android:id="@+id/titleTextView"
            android:layout_width="wrap_content"
            android:layout_height="wrap_content"
            android:layout_alignParentStart="true"
            android:layout_toStartOf="@+id/updateButton"
            android:text="Note Title"
            android:textSize="18sp"
            android:textStyle="bold"
            android:textColor="@color/orange"
            android:fontFamily="@font/poppins_regular" />

        <ImageView
            android:id="@+id/updateButton"
            android:layout_width="24dp"
            android:layout_height="24dp"
            android:layout_toStartOf="@+id/deleteButton"
            android:src="@drawable/ic_edit"
            android:layout_marginStart="8dp"
            app:tint="@color/orange"
            android:contentDescription="Edit Note" />

        <ImageView
            android:id="@+id/deleteButton"
            android:layout_width="24dp"
            android:layout_height="24dp"
            android:layout_alignParentEnd="true"
            android:src="@drawable/ic_delete"
            android:layout_marginStart="8dp"
            app:tint="@android:color/holo_red_dark"
            android:contentDescription="Delete Note" />

    </RelativeLayout>
    ```

### 4.3 Database Helper (`NotesDatabaseHelper.kt` - Delete Logic)

We need a function in `NotesDatabaseHelper` to delete a note by its ID.

*   **`deleteNode(noteId: Int)` Function:**
    ```kotlin
    // Inside NotesDatabaseHelper.kt
    fun deleteNode(noteId: Int): Int {
        val db = writableDatabase
        val whereClause = "$COLUMN_ID = ?"
        val whereArgs = arrayOf(noteId.toString())

        val rowsAffected = db.delete(TABLE_NAME, whereClause, whereArgs)
        db.close()
        return rowsAffected
    }
    ```
    *   `db.delete(tableName, whereClause, whereArgs)`: Deletes rows from the table that match the `whereClause` and `whereArgs`. It returns the number of rows deleted.

### 4.4 Adapter (`NotesAdapter.kt` - Delete Logic)

We'll add an `OnClickListener` to the `deleteButton` in `NoteViewHolder` to trigger the deletion and refresh the `RecyclerView`.

1.  **Initialize `deleteButton`:**
    ```kotlin
    // Inside NoteViewHolder in NotesAdapter.kt
    inner class NoteViewHolder(itemView: View) : RecyclerView.ViewHolder(itemView) {
        val titleTextView: TextView = itemView.findViewById(R.id.titleTextView)
        val contentTextView: TextView = itemView.findViewById(R.id.contentTextView)
        val updateButton: ImageView = itemView.findViewById(R.id.updateButton)
        val deleteButton: ImageView = itemView.findViewById(R.id.deleteButton) // Initialize the new button
    }
    ```

2.  **Set OnClickListener:**
    ```kotlin
    // Inside onBindViewHolder in NotesAdapter.kt
    import android.widget.Toast // Add this import

    override fun onBindViewHolder(holder: NoteViewHolder, position: Int) {
        val note = notes[position]
        holder.titleTextView.text = note.title
        holder.contentTextView.text = note.content

        holder.updateButton.setOnClickListener {
            val intent = Intent(holder.itemView.context, UpdateNoteActivity::class.java).apply {
                putExtra("note_id", note.id)
            }
            holder.itemView.context.startActivity(intent)
        }

        holder.deleteButton.setOnClickListener {
            val db = NotesDatabaseHelper(holder.itemView.context) // Re-initialize DB helper for access in adapter
            db.deleteNode(note.id) // Delete the note by its ID
            refreshData(db.getAllNodes()) // Refresh the RecyclerView to show updated list
            Toast.makeText(holder.itemView.context, "Note Deleted", Toast.LENGTH_SHORT).show()
        }
    }
    ```
    *   It's important to re-initialize `NotesDatabaseHelper` within the adapter's click listener or pass it as a constructor parameter to ensure it can perform database operations.
    *   After deleting, `refreshData(db.getAllNodes())` is crucial to immediately update the displayed list of notes.

Now, with all CRUD operations implemented, your Notes app is fully functional.

## Conclusion

This chapter provided a comprehensive guide to building a Notes application using SQLite in Android Studio with Kotlin, covering all four fundamental CRUD operations:

*   **Create:** We implemented functionality to add new notes via `AddNoteActivity`, storing them in the SQLite database using `NotesDatabaseHelper.insertNode()`.
*   **Read:** We displayed all notes using a `RecyclerView`, fetching data from SQLite via `NotesDatabaseHelper.getAllNodes()` and managing the display with `NotesAdapter`.
*   **Update:** We enabled editing of existing notes through `UpdateNoteActivity`, utilizing `NotesDatabaseHelper.getNodeById()` to retrieve data and `NotesDatabaseHelper.updateNode()` to save changes.
*   **Delete:** We added a delete option to each note item, removing entries from the database using `NotesDatabaseHelper.deleteNode()`.

The `NotesDatabaseHelper` class served as the central point for all database interactions, abstracting the SQLite commands. The `RecyclerView` and `NotesAdapter` were key for efficient and dynamic display of notes.

While direct SQLite offers foundational understanding, modern Android development often leverages higher-level abstractions like Room Database, which simplifies database interactions and provides compile-time checks. Stay tuned for future Android Kotlin advanced series where we will delve into topics like Room Database, APIs, MVVM architecture, Retrofit, and Coroutines to build more robust and scalable applications.