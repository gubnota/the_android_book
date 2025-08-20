# Notes App - Update Data in SQLite Database in Android Studio using Kotlin ｜ CRUD Part 3

Welcome back! In this third part of our Notes app series, we will delve into implementing the crucial "update" or "edit" functionality for our notes using an SQLite database in Android Studio with Kotlin. If you haven't yet, we highly recommend watching [Part 1 (Storing Data)](link-to-part1) and [Part 2 (Retrieving Data)](link-to-part2) where we covered storing and retrieving notes, respectively.

Let's quickly recap our current application state. When you add a new note with a title and content, it successfully saves and displays on the main screen. However, there's currently no option to modify these notes once they've been saved. Our goal in this chapter is to add that missing "edit" capability.

## Project Setup and Prerequisites

In previous parts, we established the core components of our application:
*   `Note` data class: Defines the structure of our notes.
*   `NotesAdapter`: Manages displaying notes in a `RecyclerView`.
*   `NotesDatabaseHelper`: Handles all database operations (insert, retrieve, and now update).
*   `AddNoteActivity`: For creating new notes.
*   `MainActivity`: Displays the list of notes.

For the update functionality, we will introduce a new activity: `UpdateNoteActivity`.

### Adding the Edit Icon

First, we need a visual cue for users to initiate the edit process. This will be an edit icon displayed alongside each note in the `RecyclerView`.

1.  **Add an Edit Icon Resource**: Ensure you have an appropriate edit icon (e.g., a vector asset) in your `drawable` folder.
2.  **Modify `note_item.xml`**: Open `note_item.xml`, which defines the layout for each individual note displayed in the `RecyclerView`.
3.  **Integrate an `ImageView`**: Below the `TextView` for the note's title, add an `ImageView` that will serve as our edit button.

    ```xml
    <!-- Example snippet within note_item.xml -->
    <TextView
        android:id="@+id/titleTextView"
        android:layout_width="wrap_content"
        android:layout_height="wrap_content"
        android:text="Note Title"
        android:textSize="18sp"
        android:textStyle="bold"/>

    <ImageView
        android:id="@+id/updateButton"
        android:layout_width="wrap_content"
        android:layout_height="wrap_content"
        android:src="@drawable/ic_edit" <!-- Replace with your actual edit icon -->
        android:layout_alignParentEnd="true"
        android:padding="8dp"/>
    ```
    Here, `updateButton` is the ID we'll reference to handle clicks.

### Designing the `UpdateNoteActivity` Layout

The layout for `UpdateNoteActivity` will be very similar to `AddNoteActivity`, as both require input fields for a title and content, and a button to save/update.

1.  **Create `activity_update_note.xml`**: Create a new layout file named `activity_update_note.xml`.
2.  **Copy and Paste from `activity_add_note.xml`**: Copy the entire content of `activity_add_note.xml` and paste it into `activity_update_note.xml`.
3.  **Update IDs and Text**: Crucially, modify the IDs of the elements to avoid conflicts and improve clarity.
    *   Change the heading `TextView`'s ID to `editNoteHeading` and its text to "Edit Note".
    *   Change the save `ImageView`'s ID to `updateSaveButton`.
    *   Change the title `EditText`'s ID to `updateTitleEditText`.
    *   Change the content `EditText`'s ID to `updateContentEditText`.

    By using distinct IDs, we ensure that our `UpdateNoteActivity` operates independently while maintaining a familiar user interface.

## Implementing the Update Logic

Now, let's dive into the Kotlin code to bring our update feature to life.

### Setting Up the `NotesAdapter`

The `NotesAdapter` is responsible for displaying notes and handling interactions with individual note items, including our new edit button. When a user clicks the edit button on a note, we need to launch the `UpdateNoteActivity` and pass the ID of the note that was clicked.

1.  **Initialize `updateButton`**: In the `NoteViewHolder` class within `NotesAdapter.kt`, declare and initialize the `updateButton` `ImageView` using its ID.

    ```kotlin
    class NoteViewHolder(itemView: View) : RecyclerView.ViewHolder(itemView) {
        val titleTextView: TextView = itemView.findViewById(R.id.titleTextView)
        val contentTextView: TextView = itemView.findViewById(R.id.contentTextView)
        val updateButton: ImageView = itemView.findViewById(R.id.updateButton) // Initialize the update button
    }
    ```

2.  **Set `OnClickListener`**: Inside the `onBindViewHolder` method of `NotesAdapter`, set an `OnClickListener` on `holder.updateButton`.

    ```kotlin
    override fun onBindViewHolder(holder: NoteViewHolder, position: Int) {
        val note = notes[position]
        holder.titleTextView.text = note.title
        holder.contentTextView.text = note.content

        // Set OnClickListener for the update button
        holder.updateButton.setOnClickListener {
            val intent = Intent(holder.itemView.context, UpdateNoteActivity::class.java).apply {
                // Pass the note ID to the UpdateNoteActivity
                putExtra("note_id", note.id)
            }
            holder.itemView.context.startActivity(intent)
        }
    }
    ```
    *   We create an `Intent` to navigate from the current context (`holder.itemView.context`) to `UpdateNoteActivity`.
    *   The `apply` block is used to configure the `Intent`. We use `putExtra("note_id", note.id)` to attach the unique ID of the clicked note. `"note_id"` acts as a key, which we'll use to retrieve this value in `UpdateNoteActivity`. Passing the ID is crucial because it tells `UpdateNoteActivity` *which* specific note needs to be updated.

### Enhancing `NotesDatabaseHelper`

Our `NotesDatabaseHelper` class needs two new functions: `updateNote` to modify existing records in the database, and `getNoteById` to retrieve a specific note's data based on its ID, which we'll use to pre-fill the `UpdateNoteActivity` fields.

#### `updateNote` Function

This function will take a `Note` object containing the updated data and use its ID to find and modify the corresponding record in the database.

```kotlin
class NotesDatabaseHelper(context: Context) : SQLiteOpenHelper(context, DATABASE_NAME, null, DATABASE_VERSION) {
    // ... (previous code)

    fun updateNote(note: Note): Int {
        val db = writableDatabase
        val values = ContentValues().apply {
            put(COLUMN_TITLE, note.title)
            put(COLUMN_CONTENT, note.content)
        }

        val whereClause = "$COLUMN_ID = ?"
        val whereArgs = arrayOf(note.id.toString())

        val rowsAffected = db.update(TABLE_NAME, values, whereClause, whereArgs)
        db.close()
        return rowsAffected
    }
}
```
*   We get a `writableDatabase` instance to perform write operations.
*   `ContentValues` is used to map column names to their new values (title and content).
*   `whereClause` specifies which rows to update, in this case, the row where `COLUMN_ID` matches our placeholder `?`.
*   `whereArgs` provides the actual value for the placeholder, which is the `note.id` converted to a string.
*   `db.update()` is the core method for updating data. It takes the table name, `ContentValues`, `whereClause`, and `whereArgs`.
*   Finally, the database connection is closed. The function returns the number of rows affected.

#### `getNoteById` Function

This function will fetch all details of a single note given its ID.

```kotlin
class NotesDatabaseHelper(context: Context) : SQLiteOpenHelper(context, DATABASE_NAME, null, DATABASE_VERSION) {
    // ... (previous code including updateNote)

    fun getNoteById(noteId: Int): Note {
        val db = readableDatabase
        val query = "SELECT * FROM $TABLE_NAME WHERE $COLUMN_ID = $noteId"
        val cursor = db.rawQuery(query, null)

        cursor.moveToFirst()

        val id = cursor.getInt(cursor.getColumnIndexOrThrow(COLUMN_ID))
        val title = cursor.getString(cursor.getColumnIndexOrThrow(COLUMN_TITLE))
        val content = cursor.getString(cursor.getColumnIndexOrThrow(COLUMN_CONTENT))

        cursor.close()
        db.close()
        return Note(id, title, content)
    }
}
```
*   We get a `readableDatabase` instance as we are only querying data.
*   The SQL `query` selects all columns (`SELECT *`) from our table where the `COLUMN_ID` matches the provided `noteId`.
*   `db.rawQuery()` executes the query, returning a `Cursor`.
*   `cursor.moveToFirst()` moves the cursor to the first (and only) result.
*   `cursor.getInt()` and `cursor.getString()` are used with `getColumnIndexOrThrow` to extract the `id`, `title`, and `content` from the current row of the cursor.
*   The cursor and database connection are closed.
*   Finally, a `Note` object is created and returned with the retrieved data.

### Coding the `UpdateNoteActivity`

This activity will display the existing note's data, allow the user to modify it, and then save the changes back to the database.

1.  **Rename `UpdateActivity` (Optional but Recommended)**: If you initially created `UpdateActivity`, it's good practice to rename it to `UpdateNoteActivity` for clarity. Make sure to rebuild your project after renaming to prevent build errors.

2.  **Set Up View Binding**: Enable view binding in your `build.gradle` (module level) file and set it up in your `UpdateNoteActivity` for easy access to views.

    ```kotlin
    private lateinit var binding: ActivityUpdateNoteBinding // Ensure correct binding class name
    private lateinit var db: NotesDatabaseHelper
    private var noteId: Int = -1 // Initialize noteId with a default/empty value
    ```

3.  **Initialize `NotesDatabaseHelper`**: In the `onCreate` method, initialize `db`.

    ```kotlin
    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        binding = ActivityUpdateNoteBinding.inflate(layoutInflater)
        setContentView(binding.root)

        db = NotesDatabaseHelper(this)
        // ... rest of the code
    }
    ```

4.  **Receive Note ID**: Retrieve the `note_id` passed from `NotesAdapter` via the `Intent`.

    ```kotlin
    noteId = intent.getIntExtra("note_id", -1) // -1 is the default value if ID is not found
    if (noteId == -1) {
        finish() // Close activity if no valid ID is received
        return
    }
    ```
    *   We use `intent.getIntExtra("note_id", -1)` to get the integer ID. The `-1` is a default value returned if the `note_id` extra is not found.
    *   A check ensures that if `noteId` is still `-1`, the activity finishes, as we cannot proceed without a valid note to update.

5.  **Retrieve and Display Existing Note Data**: Use `getNoteById` to fetch the note's current title and content, and populate the `EditText` fields.

    ```kotlin
    val note = db.getNoteById(noteId)
    binding.updateTitleEditText.setText(note.title)
    binding.updateContentEditText.setText(note.content)
    ```

6.  **Implement Update Button Logic**: Set an `OnClickListener` on `updateSaveButton`. When clicked, it should:
    *   Get the new title and content from the `EditText` fields.
    *   Create a `Note` object with the original `noteId` and the new title/content.
    *   Call `db.updateNote()` to save changes.
    *   Close the current activity and return to `MainActivity`.
    *   Display a confirmation `Toast`.

    ```kotlin
    binding.updateSaveButton.setOnClickListener {
        val newTitle = binding.updateTitleEditText.text.toString()
        val newContent = binding.updateContentEditText.text.toString()
        val updatedNote = Note(noteId, newTitle, newContent) // Use original ID with new data
        db.updateNote(updatedNote)
        finish() // Close UpdateNoteActivity
        Toast.makeText(this, "Changes Saved", Toast.LENGTH_SHORT).show()
    }
    ```

## Debugging and Refinements

It's common to encounter small errors during development. Let's address a common one that might occur after implementing the update feature:

**Issue:** App crashes with `itemView.updateSaveButton must not be null`.

**Reasoning:** This error typically indicates that an attempt was made to access a view that wasn't correctly initialized or doesn't exist within the specified layout. In our case, this error might arise if we mistakenly referenced `updateSaveButton` (which is in `activity_update_note.xml`) within the `NotesAdapter` (which binds `note_item.xml`). The correct ID to reference in `NotesAdapter` is `updateButton`.

**Solution:**
*   **Correct ID in `NotesAdapter`**: Double-check `NotesAdapter` to ensure that `holder.updateButton` is correctly initialized using `R.id.updateButton` (from `note_item.xml`), not `R.id.updateSaveButton` (from `activity_update_note.xml`).

    ```kotlin
    // Inside NoteViewHolder
    val updateButton: ImageView = itemView.findViewById(R.id.updateButton) // Correct ID here
    ```

*   **XML File Name and Binding Class**: If you renamed your `activity_update.xml` to `activity_update_note.xml`, ensure your view binding class in `UpdateNoteActivity.kt` reflects this change (e.g., `ActivityUpdateNoteBinding`). If you changed the XML name, rebuild your project.

By meticulously checking these points, you can resolve most common initial crashes.

## Testing the Update Feature

Now, let's run the app and test our newly implemented update functionality:

1.  **Launch the App**: Run your Android application.
2.  **Observe Edit Icons**: You should now see an edit icon next to each note displayed on the main screen.
3.  **Click an Edit Icon**: Click on the edit icon for any existing note.
4.  **`UpdateNoteActivity`**: The `UpdateNoteActivity` should launch, pre-filled with the title and content of the note you selected.
    *   Internally, the `noteId` is passed, `getNoteById` retrieves the data, and it's displayed in the `EditText` fields.
5.  **Modify Data**: Change the title and/or content in the `EditText` fields.
6.  **Click Update Button**: Tap the update button (the save icon in `UpdateNoteActivity`).
7.  **Confirmation**: A "Changes Saved" toast message should appear.
8.  **Main Screen Update**: You will be returned to the `MainActivity`, and the note you edited should now display with its updated title and content.

This seamless flow confirms that our update logic is working correctly, allowing users to modify their notes efficiently.

## Conclusion and Next Steps

Congratulations! You have successfully implemented the "Update" part of our CRUD (Create, Read, Update, Delete) Notes app. We covered:

*   Adding an edit icon to our note items.
*   Designing a dedicated `UpdateNoteActivity` layout.
*   Passing note IDs between activities using `Intent.putExtra()`.
*   Developing `updateNote()` and `getNoteById()` functions within `NotesDatabaseHelper`.
*   Handling user input and updating data in `UpdateNoteActivity`.

In the next chapter, we will complete the CRUD cycle by implementing the "Delete" functionality, allowing users to remove notes from the database.

For more updates and discussions, follow us on [Instagram](link-to-instagram) or join our [Telegram group](link-to-telegram-group). If you're new to the channel, please consider subscribing for more Android development tutorials!