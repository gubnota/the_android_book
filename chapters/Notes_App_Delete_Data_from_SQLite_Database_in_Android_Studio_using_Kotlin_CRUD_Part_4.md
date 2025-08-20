# Notes App - Delete Data from SQLite Database in Android Studio using Kotlin ｜ CRUD Part 4

Welcome back to the Notes App series! In the previous parts (Part 1, Part 2, and Part 3), we successfully implemented functionalities to store, retrieve, and update notes using an SQLite database in Android Studio. If you haven't caught up yet, it's highly recommended to watch those first.

As a quick recap, our notes are currently displayed and can be updated. However, a crucial feature is missing: the ability to delete notes. In this fourth and final part of our CRUD series for the Notes App, we will focus on implementing the delete functionality.

## Project Setup and Prerequisites

Before diving into the coding, let's briefly review the existing project structure and identify what new components are needed.

### Existing Components:
Our project currently includes:
*   `NodeData` class: Defines the structure of a note.
*   `NodesAdapter`: Handles displaying notes in a `RecyclerView`.
*   `NodeDatabaseHelper`: Manages database operations (insert, retrieve, update).
*   `AddNodeActivity`: For adding new notes.
*   `MainActivity`: Displays the list of notes.
*   `UpdateNodeActivity`: For modifying existing notes.

In this chapter, we will primarily be adding a new delete function within `NodeDatabaseHelper` and integrating it into `NodesAdapter`.

### Adding a Delete Icon
To provide a visual cue for deletion, we first need a delete icon. This icon will be placed on each note item within the `RecyclerView`.

1.  **Add the icon**: Import a suitable delete icon (e.g., `ic_delete`) into your project's `drawable` resources.
2.  **Modify `node_item.xml`**: Open `res/layout/node_item.xml`. Here, we already have `TextViews` for the title and content, and an "edit" button. We will add an `ImageView` for the delete button right beside the edit button.

    ```xml
    <!-- Inside your node_item.xml, alongside your existing edit button -->
    <ImageView
        android:id="@+id/deleteButton"
        android:layout_width="wrap_content"
        android:layout_height="wrap_content"
        android:src="@drawable/ic_delete"
        android:layout_alignParentEnd="true"
        android:layout_centerVertical="true"
        android:padding="8dp"
        android:layout_marginEnd="8dp"/>
    ```
    Ensure proper layout constraints (e.g., `layout_alignParentEnd`, `layout_centerVertical`) to position it correctly.

## Implementing the Delete Function in `NodeDatabaseHelper`

The core logic for deleting a note will reside within our `NodeDatabaseHelper` class.

1.  **Open `NodeDatabaseHelper.kt`**: This class is responsible for all database interactions.
2.  **Create `deleteNode` function**: Define a new function named `deleteNode` that takes the `nodeId` as an integer parameter.

    ```kotlin
    // Inside NodeDatabaseHelper.kt

    fun deleteNode(nodeId: Int): Int {
        val db = writableDatabase // Get a writable database instance as we are modifying data

        // Define the WHERE clause: This specifies the condition for deletion.
        // We want to delete the row where the 'id' column matches our 'nodeId'.
        val whereClause = "${COLUMN_ID} = ?"

        // Define the WHERE arguments: This provides the actual value for the placeholder (?) in the WHERE clause.
        // The nodeId needs to be converted to a String for the array.
        val whereArgs = arrayOf(nodeId.toString())

        // Execute the delete operation
        // db.delete(tableName, whereClause, whereArgs) returns the number of rows affected
        val rowsAffected = db.delete(TABLE_NAME, whereClause, whereArgs)

        db.close() // Close the database connection

        return rowsAffected // Return the number of rows deleted (e.g., 1 if successful, 0 if not found)
    }
    ```

### Understanding the `deleteNode` Function Parameters:

*   **`writableDatabase`**: We need a `writableDatabase` instance because deleting data modifies the database.
*   **`whereClause`**: This is a SQL `WHERE` clause string (e.g., `"id = ?"`) that specifies which rows to delete. The `?` acts as a placeholder for values that will be provided separately to prevent SQL injection.
*   **`whereArgs`**: This is an array of `String` values that will replace the `?` placeholders in the `whereClause` in order. In our case, `arrayOf(nodeId.toString())` ensures the `nodeId` is correctly passed to the query.
*   **`db.delete(tableName, whereClause, whereArgs)`**: This method performs the actual deletion. It takes the table name, the `WHERE` clause, and the arguments for the `WHERE` clause. It returns the number of rows deleted.

This function ensures that only the specific note corresponding to the provided `nodeId` is removed from the database.

## Integrating Delete Function into `NodesAdapter`

Now that our `deleteNode` function is ready, we need to integrate it into our `NodesAdapter` so that clicking the delete icon triggers the deletion process.

1.  **Open `NodesAdapter.kt`**: This class handles binding data to each item in the `RecyclerView`.
2.  **Declare `NodeDatabaseHelper`**: We need an instance of `NodeDatabaseHelper` to call our `deleteNode` function. It's good practice to pass this via the constructor or initialize it within the adapter. For simplicity, let's initialize it in `onCreateViewHolder` or as a member.

    ```kotlin
    // Inside NodesAdapter.kt
    class NodesAdapter(private var nodes: List<NodeData>, context: Context) :
        RecyclerView.Adapter<NodesAdapter.NodeViewHolder>() {

        private val db: NodeDatabaseHelper = NodeDatabaseHelper(context) // Initialize NodeDatabaseHelper

        // ... rest of your adapter code ...

        inner class NodeViewHolder(itemView: View) : RecyclerView.ViewHolder(itemView) {
            val titleTextView: TextView = itemView.findViewById(R.id.titleTextView)
            val contentTextView: TextView = itemView.findViewById(R.id.contentTextView)
            val updateButton: ImageView = itemView.findViewById(R.id.updateButton)
            val deleteButton: ImageView = itemView.findViewById(R.id.deleteButton) // Get reference to delete button
        }

        // ... onCreateViewHolder ...

        override fun onBindViewHolder(holder: NodeViewHolder, position: Int) {
            val node = nodes[position]
            holder.titleTextView.text = node.title
            holder.contentTextView.text = node.content

            // Set OnClickListener for the delete button
            holder.deleteButton.setOnClickListener {
                db.deleteNode(node.id) // Call the deleteNode function with the note's ID

                // Refresh the data after deletion
                // We re-fetch all notes from the database to get an updated list
                refreshData(db.getAllNodes())

                // Show a confirmation message
                Toast.makeText(holder.itemView.context, "Node Deleted", Toast.LENGTH_SHORT).show()
            }
        }

        // Existing refreshData function
        fun refreshData(newNodes: List<NodeData>) {
            nodes = newNodes
            notifyDataSetChanged() // Notify the adapter that the data has changed
        }
    }
    ```

### Key steps in `onBindViewHolder`:

*   **Get `deleteButton` reference**: Ensure you have a reference to the `deleteButton` `ImageView` from `node_item.xml` in your `NodeViewHolder`.
*   **Set `OnClickListener`**: Attach an `OnClickListener` to the `deleteButton`.
*   **Call `db.deleteNode(node.id)`**: Inside the listener, call our `deleteNode` function, passing the `id` of the current `node`.
*   **Refresh Data**: After deleting the node, it's crucial to refresh the `RecyclerView` to reflect the changes. We achieve this by calling our existing `refreshData` function, which re-fetches all notes from the database and updates the adapter.
*   **Show Toast**: Provide user feedback by displaying a "Node Deleted" toast message.

## Testing the Application

With the code implemented, it's time to test our Notes App.

1.  **Run the application** on an emulator or a physical device.
2.  **Observe the `RecyclerView`**: You should now see a delete icon on each note item.
3.  **Click a delete icon**: Tap on the delete icon next to a note you wish to remove.
4.  **Verify deletion**: The note should disappear from the list, and a "Node Deleted" toast message should appear.

## Summary of the Notes App CRUD Series

Congratulations! Our Notes App is now fully functional with complete CRUD (Create, Read, Update, Delete) capabilities. Let's briefly recap how we achieved this throughout the series:

*   **Separate Activities**: We used dedicated activities (`AddNodeActivity`, `UpdateNodeActivity`, `MainActivity`) to manage different aspects of note interaction, except for delete, which was integrated directly into the `RecyclerView` item.
*   **`NodeDatabaseHelper`**: This class, extending `SQLiteOpenHelper`, served as the central point for all database operations, encapsulating SQL queries for insertion, retrieval, update, and deletion.
*   **SQLite Database Browser**: We utilized external tools like SQLite Database Browser to inspect and verify the data stored directly in the device's database.
*   **`RecyclerView` and `NodesAdapter`**: These Android UI components were essential for efficiently displaying our list of notes. The adapter bridged the data from the database to the UI.
*   **Update by ID**: The `getNodeById` and `updateNode` functions allowed us to fetch and modify specific notes based on their unique ID.
*   **Delete Functionality**: Finally, the `deleteNode` function, employing `WHERE` clauses, enabled us to precisely remove notes from the database.

This series has provided a solid foundation for working with local data storage using SQLite in Android with Kotlin.

## What's Next?

Starting from September, we will be launching an **Android Kotlin Advanced Series**. This will delve into more complex and modern Android development topics, including:

*   **API Integration**: Working with RESTful APIs.
*   **MVVM Architecture**: Implementing the Model-View-ViewModel design pattern.
*   **Retrofit**: A type-safe HTTP client for Android and Java.
*   **Coroutines**: Asynchronous programming for Kotlin.
*   **Room Database**: A robust abstraction layer over SQLite.
*   And many more advanced concepts!

Stay tuned for exciting new content! For more updates, you can follow us on Instagram or join our Telegram group (links in the description box).

If you found this series helpful, please consider subscribing to the channel for more Android development tutorials. We'll see you in the next video!