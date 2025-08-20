# Notes App - Retrieve Data from SQLite Database in Android Studio using Kotlin ｜ CRUD Part 2

Welcome back! In this chapter, we continue our journey with the Notes app, focusing on the second part of our CRUD operations: **Retrieving (or Displaying) Data** from the SQLite database. In the [previous chapter](link-to-part-1-if-available), we successfully implemented the functionality to store notes in the SQLite database. However, as you might have noticed, the saved notes were not yet visible within the app's main screen. This chapter will cover the necessary steps to fetch and display those notes using a `RecyclerView`.

## Recap of Part 1

In the first part of this series, we established the foundation for our Notes app. This included:

*   **`NoteData` Data Class:** Defined the structure for our notes, typically including `id`, `title`, and `content`.
*   **`NotesDatabaseHelper`:** Handled the database creation, version management, and the `insertNote()` function for saving notes.
*   **`AddNoteActivity`:** Provided the user interface to input note title and content, and then used the `NotesDatabaseHelper` to save this data.

Although notes were successfully saved, they remained invisible in the `MainActivity` as we hadn't yet implemented the display feature. Our goal now is to retrieve these saved notes and present them in a user-friendly list.

## Overview: Displaying Notes with RecyclerView

To display a dynamic list of notes, the `RecyclerView` is the ideal component in Android development. Our approach will involve the following key components and steps:

1.  **Layouts:**
    *   Modify `activity_main.xml` to include a `RecyclerView`.
    *   Create a dedicated layout (`note_item.xml`) for each individual note item within the `RecyclerView`.
2.  **SQL Query:**
    *   Implement a new function in `NotesDatabaseHelper` to fetch all notes from the database.
3.  **RecyclerView Adapter:**
    *   Create a custom adapter (`NotesAdapter`) to bridge the data from our database query to the `RecyclerView` items.
4.  **Integration in `MainActivity`:**
    *   Set up the `RecyclerView` in `MainActivity`, connect it with the adapter, and ensure data is refreshed.

Let's dive into the implementation.

## Setting Up Layouts

We'll begin by defining the visual structure for our main screen and individual note items.

### Main Activity Layout (`activity_main.xml`)

First, open your `activity_main.xml` file. In the previous video, we likely had a `FloatingActionButton` for adding notes. We will now add a heading `TextView` and the `RecyclerView` itself.

```xml
<RelativeLayout xmlns:android="http://schemas.android.com/apk/res/android"
    xmlns:app="http://schemas.android.com/apk/res-auto"
    xmlns:tools="http://schemas.android.com/tools"
    android:layout_width="match_parent"
    android:layout_height="match_parent"
    tools:context=".MainActivity">

    <!-- Notes Heading -->
    <TextView
        android:id="@+id/notesHeading"
        android:layout_width="wrap_content"
        android:layout_height="wrap_content"
        android:text="Notes"
        android:textSize="24sp"
        android:textStyle="bold"
        android:layout_alignParentTop="true"
        android:layout_marginTop="16dp"
        android:layout_marginStart="16dp" />

    <!-- RecyclerView for Notes -->
    <androidx.recyclerview.widget.RecyclerView
        android:id="@+id/notesRecyclerView"
        android:layout_width="match_parent"
        android:layout_height="match_parent"
        android:layout_below="@id/notesHeading"
        android:layout_marginTop="8dp"
        android:padding="8dp" />

    <!-- Floating Action Button (from Part 1) -->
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
        android:contentDescription="Add New Note"
        android:src="@drawable/ic_add"
        app:tint="@android:color/white" />

</RelativeLayout>
```

Here, we use a `RelativeLayout` as the parent. Inside, we have a `TextView` with the ID `notesHeading` and a `RecyclerView` with the ID `notesRecyclerView`, positioned below the heading. The `FloatingActionButton` from Part 1 remains at the bottom right.

### Note Item Layout (`note_item.xml`)

Next, we need a layout that defines how each individual note will appear in the `RecyclerView`.
Right-click on your `layout` folder, then select `New` > `Layout Resource File`. Name it `note_item.xml` and choose `CardView` as the root element for a clean, card-like appearance.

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
        android:orientation="vertical"
        android:padding="16dp">

        <RelativeLayout
            android:layout_width="match_parent"
            android:layout_height="wrap_content">

            <!-- Title TextView -->
            <TextView
                android:id="@+id/titleTextView"
                android:layout_width="match_parent"
                android:layout_height="wrap_content"
                android:text="Note Title"
                android:textSize="18sp"
                android:textStyle="bold"
                android:maxLines="1"
                android:ellipsize="end"
                android:layout_marginEnd="48dp" /> <!-- Space for future edit/delete icons -->

            <!-- Placeholder for future Edit/Delete icons -->
            <!-- <ImageView
                android:id="@+id/editButton"
                android:layout_width="24dp"
                android:layout_height="24dp"
                android:layout_alignParentEnd="true"
                android:layout_marginEnd="24dp"
                android:src="@drawable/ic_edit" />

            <ImageView
                android:id="@+id/deleteButton"
                android:layout_width="24dp"
                android:layout_height="24dp"
                android:layout_alignParentEnd="true"
                android:src="@drawable/ic_delete" /> -->

        </RelativeLayout>

        <!-- Content TextView -->
        <TextView
            android:id="@+id/contentTextView"
            android:layout_width="match_parent"
            android:layout_height="wrap_content"
            android:text="Note content goes here. This can be a longer description of the note."
            android:textSize="14sp"
            android:layout_marginTop="4dp"
            android:maxLines="3"
            android:ellipsize="end" />

    </LinearLayout>

</androidx.cardview.widget.CardView>
```

This layout features a `CardView` containing a `LinearLayout` with vertical orientation. Inside, we use a `RelativeLayout` to hold the `titleTextView`. A separate `contentTextView` is placed below it. This simple structure effectively displays the title and a snippet of the content for each note. In upcoming chapters, we will expand this layout to include edit and delete options.

## Implementing the Database Query

Now that our layouts are ready, we need a way to fetch all the saved notes from our SQLite database. This logic will reside within our `NotesDatabaseHelper` class.

### The `getAllNotes()` Function

Open your `NotesDatabaseHelper.kt` file. You should already have the `onCreate`, `onUpgrade`, and `insertNote` functions. We will add a new function called `getAllNotes()`.

```kotlin
// In NotesDatabaseHelper.kt
class NotesDatabaseHelper(context: Context) : SQLiteOpenHelper(context, DATABASE_NAME, null, DATABASE_VERSION) {

    // ... existing constants and methods (onCreate, onUpgrade, insertNote) ...

    fun getAllNotes(): List<NoteData> {
        val notesList = mutableListOf<NoteData>() // Use mutable list as it will be modified
        val db = readableDatabase // We only need to read data, so use readableDatabase
        val query = "SELECT * FROM $TABLE_NAME" // SQL query to select all columns from the notes table
        val cursor = db.rawQuery(query, null) // Execute the query and store result in a Cursor

        // Iterate through rows using cursor
        while (cursor.moveToNext()) {
            // Retrieve data by column index
            val id = cursor.getInt(cursor.getColumnIndexOrThrow(COLUMN_ID))
            val title = cursor.getString(cursor.getColumnIndexOrThrow(COLUMN_TITLE))
            val content = cursor.getString(cursor.getColumnIndexOrThrow(COLUMN_CONTENT))

            // Create a NoteData object and add it to the list
            val note = NoteData(id, title, content)
            notesList.add(note)
        }

        cursor.close() // Always close the cursor to release resources
        db.close() // Close the database connection

        return notesList // Return the list of notes
    }
}
```

Let's break down the `getAllNotes()` function:

*   **`notesList`:** A `MutableList<NoteData>` is initialized to store the retrieved notes. `MutableList` is chosen because we will be adding `NoteData` objects to it dynamically.
*   **`readableDatabase`:** We obtain a `readableDatabase` instance. This is efficient as we only intend to read data, not modify it.
*   **`query`:** The SQL query `SELECT * FROM $TABLE_NAME` is used. This standard SQL command retrieves all columns (`*`) from our `notes` table.
*   **`rawQuery()`:** The `rawQuery()` method executes the SQL query, and the results are stored in a `Cursor` object. A `Cursor` is essentially a pointer to a row in the query result, allowing us to iterate through the data.
*   **`while (cursor.moveToNext())`:** This loop iterates through each row returned by the query. `moveToNext()` moves the cursor to the next row and returns `true` if there is a next row, `false` otherwise.
*   **Data Retrieval:** Inside the loop, `cursor.getInt()` and `cursor.getString()` are used to retrieve values from the current row. `getColumnIndexOrThrow()` ensures we get the correct column index for `COLUMN_ID`, `COLUMN_TITLE`, and `COLUMN_CONTENT`.
*   **`NoteData` Object Creation:** The retrieved `id`, `title`, and `content` are used to create a `NoteData` object, which is then added to `notesList`.
*   **Resource Management:** It's crucial to `cursor.close()` and `db.close()` after you are done with them to free up system resources and prevent memory leaks.
*   **Return Value:** Finally, the function returns the `notesList`, containing all `NoteData` objects from the database.

## Building the RecyclerView Adapter

The `RecyclerView` adapter acts as a bridge between your data (the `List<NoteData>` we just retrieved) and the `RecyclerView` itself. It tells the `RecyclerView` how to display each item.

Create a new Kotlin class named `NotesAdapter.kt`.

```kotlin
// In NotesAdapter.kt
class NotesAdapter(private var notes: List<NoteData>, private val context: Context) :
    RecyclerView.Adapter<NotesAdapter.NoteViewHolder>() {

    // 1. NoteViewHolder Inner Class
    class NoteViewHolder(itemView: View) : RecyclerView.ViewHolder(itemView) {
        val titleTextView: TextView = itemView.findViewById(R.id.titleTextView)
        val contentTextView: TextView = itemView.findViewById(R.id.contentTextView)
    }

    // 2. onCreateViewHolder
    override fun onCreateViewHolder(parent: ViewGroup, viewType: Int): NoteViewHolder {
        val view = LayoutInflater.from(parent.context).inflate(R.layout.note_item, parent, false)
        return NoteViewHolder(view)
    }

    // 3. onBindViewHolder
    override fun onBindViewHolder(holder: NoteViewHolder, position: Int) {
        val note = notes[position] // Get the NoteData object at the current position
        holder.titleTextView.text = note.title // Set the title
        holder.contentTextView.text = note.content // Set the content
    }

    // 4. getItemCount
    override fun getItemCount(): Int = notes.size // Return the total number of notes

    // 5. Refresh Data Function
    fun refreshData(newNotes: List<NoteData>) {
        notes = newNotes
        notifyDataSetChanged() // Inform the RecyclerView that the data set has changed
    }
}
```

Let's break down the components of our `NotesAdapter`:

### The `NoteViewHolder`

This nested class holds references to the views within each `note_item.xml` layout. It's crucial for efficient `RecyclerView` performance as it prevents repeated `findViewById()` calls.

```kotlin
class NoteViewHolder(itemView: View) : RecyclerView.ViewHolder(itemView) {
    val titleTextView: TextView = itemView.findViewById(R.id.titleTextView)
    val contentTextView: TextView = itemView.findViewById(R.id.contentTextView)
}
```

### Adapter Core Methods

Every `RecyclerView.Adapter` must override three abstract methods:

1.  **`onCreateViewHolder(parent: ViewGroup, viewType: Int): NoteViewHolder`**:
    This method is called when the `RecyclerView` needs a new `ViewHolder` to represent an item. We inflate our `note_item.xml` layout and create a new `NoteViewHolder` from it.

    ```kotlin
    override fun onCreateViewHolder(parent: ViewGroup, viewType: Int): NoteViewHolder {
        val view = LayoutInflater.from(parent.context).inflate(R.layout.note_item, parent, false)
        return NoteViewHolder(view)
    }
    ```

2.  **`onBindViewHolder(holder: NoteViewHolder, position: Int)`**:
    This method is called to display the data at the specified `position`. We get the `NoteData` object from our `notes` list at that `position` and then set the text for the `titleTextView` and `contentTextView` in the `holder`.

    ```kotlin
    override fun onBindViewHolder(holder: NoteViewHolder, position: Int) {
        val note = notes[position]
        holder.titleTextView.text = note.title
        holder.contentTextView.text = note.content
    }
    ```

3.  **`getItemCount(): Int`**:
    This method simply returns the total number of items in the data set.

    ```kotlin
    override fun getItemCount(): Int = notes.size
    ```

### Refreshing Data

A crucial aspect for dynamic data display is the ability to refresh the `RecyclerView` when the underlying data changes (e.g., a new note is added).

```kotlin
fun refreshData(newNotes: List<NoteData>) {
    notes = newNotes
    notifyDataSetChanged()
}
```

This `refreshData()` function updates the `notes` list of the adapter with the new data and then calls `notifyDataSetChanged()`. This method tells the `RecyclerView` to re-draw all its items, reflecting the updated data.

## Integrating with MainActivity

Finally, we connect all the pieces in our `MainActivity.kt` file.

Open `MainActivity.kt`. We will declare our `NotesDatabaseHelper` and `NotesAdapter`, then set up the `RecyclerView` and ensure the data is displayed and refreshed.

```kotlin
// In MainActivity.kt
import android.content.Intent
import android.os.Bundle
import androidx.appcompat.app.AppCompatActivity
import androidx.recyclerview.widget.LinearLayoutManager
import com.example.notesapp.databinding.ActivityMainBinding

class MainActivity : AppCompatActivity() {

    private lateinit var binding: ActivityMainBinding
    private lateinit var db: NotesDatabaseHelper
    private lateinit var notesAdapter: NotesAdapter

    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        binding = ActivityMainBinding.inflate(layoutInflater)
        setContentView(binding.root)

        // Initialize database helper
        db = NotesDatabaseHelper(this)

        // Initialize the adapter with all notes from the database
        // and set up RecyclerView
        notesAdapter = NotesAdapter(db.getAllNotes(), this)
        binding.notesRecyclerView.layoutManager = LinearLayoutManager(this)
        binding.notesRecyclerView.adapter = notesAdapter

        // Set click listener for the Add Note button (from Part 1)
        binding.addButton.setOnClickListener {
            val intent = Intent(this, AddNoteActivity::class.java)
            startActivity(intent)
        }
    }

    override fun onResume() {
        super.onResume()
        // Refresh data every time the activity is resumed (e.g., after adding a new note)
        notesAdapter.refreshData(db.getAllNotes())
    }
}
```

Let's break down the integration:

### Initializing Components

*   **View Binding:** We use View Binding to easily access views in our layout (e.g., `binding.notesRecyclerView`).
*   **`db`:** An instance of `NotesDatabaseHelper` is initialized.
*   **`notesAdapter`:** An instance of `NotesAdapter` is created. Importantly, we pass `db.getAllNotes()` to its constructor, which means the adapter is initially populated with all existing notes from the database. We also pass `this` as the context.

### Configuring the RecyclerView

*   **`layoutManager`:** We set a `LinearLayoutManager` for the `notesRecyclerView`. This manager arranges items in a linear list (either vertically or horizontally). You could opt for `GridLayoutManager` or `StaggeredGridLayoutManager` for different visual arrangements.
*   **`adapter`:** We set our `notesAdapter` to the `notesRecyclerView`. This tells the `RecyclerView` to use our custom adapter to manage and display its items.

### Automatic Data Refresh

The `onResume()` lifecycle method is crucial for ensuring our note list stays updated.

```kotlin
override fun onResume() {
    super.onResume()
    notesAdapter.refreshData(db.getAllNotes())
}
```

*   **`onResume()`:** This method is called every time the activity comes to the foreground (e.g., when the app is first opened, or when the user returns from `AddNoteActivity` after saving a note).
*   **`notesAdapter.refreshData(db.getAllNotes())`:** Inside `onResume()`, we call the `refreshData()` function of our adapter, passing it the latest list of notes fetched directly from the database using `db.getAllNotes()`. This automatically updates the `RecyclerView` without requiring the user to manually click a refresh button.

## Conclusion

With all these components in place, our Notes app can now successfully retrieve and display notes from the SQLite database. If you run the application:

1.  You will immediately see any notes you created in Part 1.
2.  If you click the "Add Note" button, create a new note, and save it, you will observe that upon returning to `MainActivity`, the new note instantly appears in the list without any manual refresh action.

The title and content from your notes will be displayed clearly in the `RecyclerView`, as defined by the `note_item.xml` layout.

In the [next chapter](link-to-part-3-if-available), we will further enhance our Notes app by implementing the **Update** and **Delete** functionalities for our notes, completing the CRUD operations. Stay tuned!