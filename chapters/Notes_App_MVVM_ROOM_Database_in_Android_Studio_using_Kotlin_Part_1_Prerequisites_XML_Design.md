# Notes App (MVVM + ROOM Database) in Android Studio using Kotlin ｜ Part 1： Prerequisites & XML Design

Welcome to a new series where we'll build an advanced Notes Application in Android Studio using Kotlin. This project leverages the powerful MVVM (Model-View-ViewModel) architectural pattern along with the Room Persistence Library for robust data storage. While I've previously developed a basic notes app using SQLite and an MVVM-based app with Retrofit and Room (which you can explore for a deeper dive into MVVM and Room), this series focuses on creating a comprehensive and polished notes experience.

Let's begin by understanding the core features and the foundational setup for our application.

## 1. App Features & Project Overview

Our Notes App will be feature-rich, despite its minimalist design. The key functionalities include:
*   **Adding New Notes**: Create and save new notes.
*   **Displaying Notes**: Notes will be displayed in an appealing staggered layout.
*   **Updating Notes**: Edit existing notes.
*   **Deleting Notes**: Remove notes from the database.
*   **Searching Notes**: Quickly find specific notes using a search functionality.

Developing this application involves a significant amount of code, which we've broken down into four manageable parts to ensure clarity and ease of understanding:
*   **Part 1: Prerequisites & XML Design** (This chapter) - Covers initial setup, dependencies, and user interface design.
*   **Part 2: Room Database** - Focuses on setting up the Room database, including Entities, DAOs, and the Database class.
*   **Part 3: Adapter & ViewModel** - Deals with the RecyclerView Adapter and the ViewModel for data handling and UI communication.
*   **Part 4: Fragments & Final Output** - Integrates all components, implements fragment logic, and delivers the final working application.

## 2. Technical Architecture

Before diving into the code, let's outline the technical components that will form the backbone of our Notes App. We recommend using the latest Android Studio version (e.g., 2023.1.1 or later) for optimal compatibility.

Here's a quick look at the architectural flow:
*   **User Interface**:
    *   A blank screen will appear if no notes are available.
    *   If notes exist, they will be displayed in a `RecyclerView` using a staggered layout. This requires a custom **Adapter**.
*   **Data Persistence**:
    *   Notes will be securely saved in the **Room Database**. Room comprises three main components:
        *   **Entity**: Represents a table within the database.
        *   **DAO (Data Access Object)**: Defines methods for interacting with the database.
        *   **Database**: The main access point for the underlying connection.
*   **Data Handling & Logic**:
    *   Database operations will be managed by a **Repository**, abstracting the data source.
    *   **ViewModel** will serve as the communication layer between the UI (Fragments) and the Repository, ensuring UI-related data survives configuration changes.
*   **Navigation & User Flow**:
    *   The app will primarily use three **Fragments**:
        *   **Home Fragment**: Displays all notes.
        *   **Add Note Fragment**: For adding new notes.
        *   **Edit Note Fragment**: For modifying existing notes.
    *   The **delete** feature will be implemented within the `Edit Note Fragment`.
    *   The **search** functionality will reside in the `Home Fragment`.

## 3. Getting Started: Project Setup

To begin, create a new Android Studio project. Choose the **Empty Views Activity** template. Name your application "Notes App" or your preferred title.

> **Developer Tip**: As a developer, your primary focus should always be on **logic** rather than just design. To streamline the setup process for this chapter, the source code for prerequisites and XML layouts will be provided. However, it's crucial to follow along with the explanations for important parts rather than blindly copying the code.

## 4. Prerequisites Deep Dive

Let's configure our project with the necessary dependencies and resources.

### 4.1. Gradle Configuration

We'll be using Room Database, ViewModel, and Navigation Components, all of which require specific dependencies.

1.  **`build.gradle (Project: YourAppName)`**:
    *   Add the necessary plugins and dependencies for Navigation and KSP (Kotlin Symbol Processing). KSP is a modern and often preferred alternative to KAPT (Kotlin Annotation Processing Tool).
    *   **Do not click "Sync Now" yet.**

2.  **`build.gradle (Module: app)`**:
    *   Carefully integrate the following:
        *   **Plugins**: Ensure KSP, Parcelize, and Safe Args plugins are applied.
        *   **`buildFeatures`**: Enable `dataBinding = true`.
        *   **Dependencies**: Include dependencies for Room, Coroutines (for asynchronous operations), Navigation, and ViewModel.
    *   Now, **click "Sync Now"** to download all dependencies. After synchronization, close all open Gradle tabs.

### 4.2. AndroidManifest.xml

We need to add metadata for the Room library in your `AndroidManifest.xml` file. This is a simple but crucial step for Room to function correctly.

### 4.3. Resource Files (`res` folder)

Next, we'll set up our core resource files:

1.  **`colors.xml`**:
    *   Define two prominent colors for our app's theme:
        *   **Pink**: Hex value `#F88379`
        *   **Red**: Hex value `#C13B34`
    *   *(You can find various color hex codes on websites dedicated to color palettes to customize your app's look.)*

2.  **`strings.xml`**:
    *   Update the default app name string to "Notes" or your chosen app name.

3.  **`themes.xml`**:
    *   Change the parent theme to `Theme.MaterialComponents.DayNight.DarkActionBar`. The action bar will play a vital role, housing features like save, delete, and search options.
    *   Apply any additional theme configurations needed.

### 4.4. Drawable Folder

We'll add essential icons and a custom background to our `drawable` folder:

1.  **Icons**:
    *   Add four primary icons: `delete`, `search`, `add`, and `edit`.
2.  **Background Image**:
    *   Include a background image that will be displayed when there are no notes (i.e., in the empty state of the app).
3.  **Custom Border**:
    *   Create a new `drawable` resource file named `pink_border.xml`.
    *   Define its `shape` as `rectangle` and add the necessary code to create a pink border. This will be used for both `EditText` fields and the note items in the `RecyclerView`.

### 4.5. Menu Files

Our app will feature menu items on the action bar for key functionalities across different fragments.

1.  **Create `menu` Directory**: Inside the `res` folder, create a new directory named `menu`.
2.  **`home_menu.xml`**:
    *   Create this file inside the `menu` directory.
    *   It will contain a `search` menu item with a search icon, displayed on the action bar of the `Home Fragment`.
3.  **`menu_add_note.xml`**:
    *   Create this file.
    *   It will include a "Save" text item with no icon, displayed on the action bar of the `Add Note Fragment`.
4.  **`menu_edit_note.xml`**:
    *   Create this file.
    *   It will feature a `delete` icon, displayed on the action bar of the `Edit Note Fragment`.

## 5. Package & Fragment Setup

To organize our codebase and prepare for UI design, let's create the necessary packages and fragments.

### 5.1. Packages

Create the following packages in your project's main source folder (e.g., `com.yourdomain.notesapp`):

*   `adapter`: Will house the `RecyclerView` adapter.
*   `database`: For Room's DAO and Database classes.
*   `model`: For our Room Entity class.
*   `repository`: To manage data operations.
*   `viewmodel`: For our ViewModel and ViewModel Factory.

### 5.2. Fragments

Create a new package named `fragments` and then add three new fragments within it:

*   `AddNoteFragment`
*   `EditNoteFragment`
*   `HomeFragment`

With packages and fragments ready, we can now proceed to design their respective layouts.

## 6. XML Layout Design

Let's design the user interfaces for our activity and fragments. Remember, we'll also need a layout for the individual note items in the `RecyclerView`.

1.  **`note_layout.xml`**:
    *   Create a new `layout` resource file named `note_layout.xml`. This will define how each individual note appears in the `RecyclerView`.
    *   Use a `LinearLayout` with the `pink_border` drawable as its background.
    *   Include a `TextView` with ID `note_title` to display the note's title.
    *   Include another `TextView` with ID `note_description` for the note's content.
        *   **Important**: Set the `maxHeight` of the description `TextView` to `170dp` (you can customize this).
        *   **Common Mistake**: Ensure the `CardView` (or parent container if not using CardView) for this layout has its `android:layout_height` set to `wrap_content`.

2.  **`fragment_home.xml`**:
    *   This layout will display all notes and an action button to add new ones.
    *   **Data Binding**: Ensure the root element starts with `<layout>`.
    *   Elements:
        *   A `FloatingActionButton` with ID `add_note_fab` and an `add` icon.
        *   A `RecyclerView` with ID `home_recycler_view` to display notes.
        *   An `ImageView` with ID `empty_notes_image` which will display the "no notes" background image.
    *   **Visibility**: Set the `visibility` of both the `RecyclerView` and `ImageView` to `gone` initially, as their visibility will be dynamically handled by the application logic.

3.  **`fragment_add_note.xml`**:
    *   This layout is for adding new notes.
    *   **Data Binding**: Root element starts with `<layout>`.
    *   Elements:
        *   A `TextView` serving as a heading (consider using a "Pop-ins" font for better aesthetics; ensure it's available or provided).
        *   An `EditText` with ID `add_note_title` for the note's title.
        *   Another `EditText` with ID `add_note_description` for the note's content.

4.  **`fragment_edit_note.xml`**:
    *   This layout is very similar to `fragment_add_note.xml`, but for editing existing notes.
    *   **Data Binding**: Root element starts with `<layout>`.
    *   Elements:
        *   An `EditText` with ID `edit_note_title`.
        *   An `EditText` with ID `edit_note_description`.
        *   A `FloatingActionButton` with ID `edit_note_fab` and an `edit` icon, which will save the edited note.

5.  **`activity_main.xml`**:
    *   This main activity layout will host our fragments.
    *   It will contain a `FragmentContainerView`, which also acts as our `NavHostFragment`. This container is crucial for navigating between different fragments.
    *   Ensure the `NavHostFragment` is correctly configured to use our navigation graph.

## 7. Navigation Graph (`nav_graph.xml`)

Navigation Components simplify fragment transitions. Let's set up our navigation graph.

1.  **Create `navigation` Directory**: Inside the `res` folder, create a new directory named `navigation`.
2.  **Create `nav_graph.xml`**: Inside the `navigation` directory, create a new `Navigation Resource File` named `nav_graph.xml`.
3.  **Define Destinations**:
    *   Add all three fragments (`HomeFragment`, `AddNoteFragment`, `EditNoteFragment`) as destinations in the graph.
4.  **Define Navigation Flow (Actions)**:
    *   **Initial Flow**: Set `HomeFragment` as the **Start Destination**.
    *   **Add Note Flow**: When the user clicks the "add" FAB in `HomeFragment`, it should navigate to `AddNoteFragment`.
    *   **Edit Note Flow**: When the user clicks on a note item in `HomeFragment`, it should navigate to `EditNoteFragment`.
    *   **Save & Return Flow (Add Note)**: After saving a new note in `AddNoteFragment`, the user should be instantly navigated back to `HomeFragment`.
    *   **Save & Return Flow (Edit Note)**: After saving an edited note in `EditNoteFragment`, the user should also be instantly navigated back to `HomeFragment`.
5.  **Data Transfer (Arguments)**:
    *   The `EditNoteFragment` will need to receive data (the note's details) from the `HomeFragment`. This will be handled using the `argument` tag within the `nav_graph.xml`. We'll delve deeper into this aspect when we connect with the database in the next video.

## Conclusion

Congratulations! You've completed the foundational setup for our Notes App. We've covered all the prerequisites, configured our Gradle files, set up essential resources, defined our application's structure with packages and fragments, and laid out the user interface and navigation flow.

From the next chapter, the real logic begins as we dive into integrating the Room Database. Stay tuned!

*(For more updates and discussions, you can follow us on Instagram or join our Telegram group. Links will be in the video description.)*