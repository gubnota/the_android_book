# Retrieve Data from Firebase Realtime Database in Android Studio ｜ CRUD - Read ｜ Kotlin

This chapter marks a continuation of our journey with Firebase Realtime Database in Android Studio, focusing specifically on the **Read** operation within the CRUD (Create, Read, Update, Delete) framework. Building upon our previous discussion on storing data, we will now learn how to efficiently retrieve and display this stored information.

In a typical client-admin module architecture, reading data often falls under the **client module's** responsibilities, allowing users to view information. The creation, updating, and deletion of data are generally part of the **admin module**, where data management takes place. For this tutorial, we will concentrate on the client-side implementation of data retrieval.

## 1. Project Setup and UI Preparation

Before diving into the core logic, we need to ensure our project is correctly configured and our user interface is ready to display the retrieved data. Remember, our project is structured with two separate modules: `client` and `admin`. We will be working exclusively within the `client` module for this read operation.

### 1.1. Color and Theme Configuration

To enhance the visual appeal, we'll introduce a new color and integrate it into our application's theme.

1.  **Define a New Color:**
    Open `app/src/main/res/values/colors.xml` and add the following color definition:

    ```xml
    <color name="green">#4FA853</color>
    ```

2.  **Update Theme:**
    Open `app/src/main/res/values/themes.xml` (or `themes.xml (night)`) and modify the `AppTheme` style to incorporate the new color:

    ```xml
    <style name="Theme.YourAppName" parent="Theme.MaterialComponents.DayNight.NoActionBar">
        <!-- Primary brand color. -->
        <item name="colorPrimary">@color/green</item>
        <item name="colorPrimaryVariant">@color/green</item>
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
    Ensure your `colorPrimary` and `colorPrimaryVariant` are set to `@color/green`.

### 1.2. Gradle Module Configuration (View Binding)

View Binding is a powerful feature that allows you to more easily write code that interacts with views. To enable it for our `client` module:

1.  Open the module-level `build.gradle` file (typically `app/build.gradle` if 'app' is your client module).
2.  Inside the `android { ... }` block, add the `buildFeatures` block:

    ```gradle
    android {
        // ... other configurations

        buildFeatures {
            viewBinding = true
        }
    }
    ```

3.  Click **Sync Now** to apply the changes.

### 1.3. Drawable Resource for UI Elements

To give our EditText a distinct look, we'll create a custom drawable for its border.

1.  Right-click on the `drawable` folder (`app/src/main/res/drawable`).
2.  Select `New` > `Drawable Resource File`.
3.  Set the **File name** to `green_border.xml`.
4.  Set the **Root element** to `shape`.
5.  Click `OK`.
6.  Add the following XML code to `green_border.xml`:

    ```xml
    <?xml version="1.0" encoding="utf-8"?>
    <shape xmlns:android="http://schemas.android.com/apk/res/android"
        android:shape="rectangle">
        <stroke
            android:width="2dp"
            android:color="@color/green" />
        <corners android:radius="30dp" />
    </shape>
    ```
    This creates a rectangular shape with a 2dp green stroke and rounded corners.

### 1.4. Designing the Layout (`activity_main.xml`)

Our `activity_main.xml` will contain an EditText for searching by vehicle number, a search button, and several TextViews to display the retrieved data (Owner Name, Vehicle Brand, Vehicle Audio). Due to the extensive XML code, a simplified structure is provided, and the full source code is typically linked in the video's description.

Here's the conceptual structure for `activity_main.xml`:

```xml
<?xml version="1.0" encoding="utf-8"?>
<androidx.constraintlayout.widget.ConstraintLayout xmlns:android="http://schemas.android.com/apk/res/android"
    xmlns:app="http://schemas.android.com/apk/res-auto"
    xmlns:tools="http://schemas.android.com/tools"
    android:layout_width="match_parent"
    android:layout_height="match_parent"
    android:background="@drawable/your_background_image" <!-- Assuming you have a background -->
    tools:context=".MainActivity">

    <EditText
        android:id="@+id/searchVehicleNumber"
        android:layout_width="0dp"
        android:layout_height="wrap_content"
        android:layout_marginHorizontal="30dp"
        android:layout_marginTop="50dp"
        android:hint="Search by Vehicle Number"
        android:background="@drawable/green_border"
        android:padding="12dp"
        android:inputType="text"
        app:layout_constraintEnd_toEndOf="parent"
        app:layout_constraintStart_toStartOf="parent"
        app:layout_constraintTop_toTopOf="parent" />

    <Button
        android:id="@+id/searchButton"
        android:layout_width="0dp"
        android:layout_height="wrap_content"
        android:layout_marginHorizontal="30dp"
        android:layout_marginTop="20dp"
        android:text="Search"
        android:backgroundTint="@color/green"
        android:textColor="@android:color/white"
        app:layout_constraintEnd_toEndOf="parent"
        app:layout_constraintStart_toStartOf="parent"
        app:layout_constraintTop_toBottomOf="@id/searchVehicleNumber" />

    <!-- Container for displaying results -->
    <LinearLayout
        android:layout_width="0dp"
        android:layout_height="wrap_content"
        android:layout_marginHorizontal="30dp"
        android:layout_marginTop="40dp"
        android:orientation="vertical"
        app:layout_constraintEnd_toEndOf="parent"
        app:layout_constraintStart_toStartOf="parent"
        app:layout_constraintTop_toBottomOf="@id/searchButton">

        <!-- Owner Name -->
        <LinearLayout
            android:layout_width="match_parent"
            android:layout_height="wrap_content"
            android:orientation="horizontal"
            android:paddingVertical="8dp">
            <TextView
                android:layout_width="wrap_content"
                android:layout_height="wrap_content"
                android:text="Owner Name: "
                android:textStyle="bold" />
            <TextView
                android:id="@+id/ownerName"
                android:layout_width="wrap_content"
                android:layout_height="wrap_content"
                android:text="N/A" />
        </LinearLayout>

        <View
            android:layout_width="match_parent"
            android:layout_height="1dp"
            android:background="@android:color/darker_gray" />

        <!-- Vehicle Brand -->
        <LinearLayout
            android:layout_width="match_parent"
            android:layout_height="wrap_content"
            android:orientation="horizontal"
            android:paddingVertical="8dp">
            <TextView
                android:layout_width="wrap_content"
                android:layout_height="wrap_content"
                android:text="Vehicle Brand: "
                android:textStyle="bold" />
            <TextView
                android:id="@+id/vehicleBrand"
                android:layout_width="wrap_content"
                android:layout_height="wrap_content"
                android:text="N/A" />
        </LinearLayout>

        <View
            android:layout_width="match_parent"
            android:layout_height="1dp"
            android:background="@android:color/darker_gray" />

        <!-- Vehicle Audio -->
        <LinearLayout
            android:layout_width="match_parent"
            android:layout_height="wrap_content"
            android:orientation="horizontal"
            android:paddingVertical="8dp">
            <TextView
                android:layout_width="wrap_content"
                android:layout_height="wrap_content"
                android:text="Vehicle Audio: "
                android:textStyle="bold" />
            <TextView
                android:id="@+id/vehicleAudio"
                android:layout_width="wrap_content"
                android:layout_height="wrap_content"
                android:text="N/A" />
        </LinearLayout>

    </LinearLayout>

</androidx.constraintlayout.widget.ConstraintLayout>
```

This layout sets up an input field for the vehicle number, a button to trigger the search, and three pairs of TextViews to label and display the retrieved owner name, vehicle brand, and vehicle audio, separated by simple dividers.

## 2. Kotlin Implementation (`MainActivity.kt`)

Now, let's write the Kotlin code to handle data retrieval, processing, and display.

### 2.1. Full `MainActivity.kt` Code

The following code provides the complete implementation for `MainActivity.kt`, including View Binding initialization, the button click listener, and the `readData` function.

```kotlin
package com.example.yourprojectname // Your actual package name

import androidx.appcompat.app.AppCompatActivity
import android.os.Bundle
import android.widget.Toast
import com.example.yourprojectname.databinding.ActivityMainBinding // Ensure this import matches your project structure
import com.google.firebase.database.DatabaseReference
import com.google.firebase.database.FirebaseDatabase

class MainActivity : AppCompatActivity() {

    private lateinit var binding: ActivityMainBinding // Declare binding
    private lateinit var database: DatabaseReference // Declare database reference

    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        binding = ActivityMainBinding.inflate(layoutInflater) // Initialize binding
        setContentView(binding.root)

        // Set up the click listener for the search button
        binding.searchButton.setOnClickListener {
            // Get the vehicle number from the search EditText
            val searchVehicleNumber = binding.searchVehicleNumber.text.toString()

            // Check if the search input is not empty
            if (searchVehicleNumber.isNotEmpty()) {
                // Call the readData function with the entered vehicle number
                readData(searchVehicleNumber)
            } else {
                // If the input is empty, prompt the user
                Toast.makeText(this, "Please enter the vehicle number", Toast.LENGTH_SHORT).show()
            }
        }
    }

    /**
     * Reads vehicle data from Firebase Realtime Database based on the provided vehicle number.
     * Displays the retrieved data or appropriate messages to the user.
     */
    private fun readData(vehicleNumber: String) {
        // Initialize database reference to the "Vehicle Information" node.
        // Make sure "Vehicle Information" exactly matches your database root node for vehicles.
        database = FirebaseDatabase.getInstance().getReference("Vehicle Information")

        // Use the get() method to retrieve data for the specific vehicle number.
        database.child(vehicleNumber).get().addOnSuccessListener { dataSnapshot ->
            // Check if data exists for the given vehicle number.
            if (dataSnapshot.exists()) {
                // Retrieve values for ownerName, vehicleBrand, and vehicleAudio.
                // Ensure these keys exactly match what you stored in Firebase.
                val ownerName = dataSnapshot.child("ownerName").value
                val vehicleBrand = dataSnapshot.child("vehicleBrand").value
                val vehicleAudio = dataSnapshot.child("vehicleAudio").value

                // Display a success message.
                Toast.makeText(this, "Results Found", Toast.LENGTH_SHORT).show()

                // Clear the search input field.
                binding.searchVehicleNumber.text.clear()

                // Convert retrieved values to String and display them in the respective TextViews.
                binding.ownerName.text = ownerName.toString()
                binding.vehicleBrand.text = vehicleBrand.toString()
                binding.vehicleAudio.text = vehicleAudio.toString()
            } else {
                // If data does not exist, inform the user.
                Toast.makeText(this, "Vehicle Number does not exist", Toast.LENGTH_SHORT).show()
            }
        }.addOnFailureListener {
            // Handle failure to retrieve data.
            Toast.makeText(this, "Something went wrong", Toast.LENGTH_SHORT).show()
        }
    }
}
```

### 2.2. Explanation of Core Logic

Let's break down the key components of our `MainActivity.kt` code:

#### **Search Button Logic (`onCreate` method)**

Inside the `onCreate` method, after initializing View Binding, we attach an `OnClickListener` to our `searchButton`.

*   **`binding.searchButton.setOnClickListener { ... }`**: This block executes when the search button is tapped.
*   **`val searchVehicleNumber = binding.searchVehicleNumber.text.toString()`**: We retrieve the text entered by the user in the `searchVehicleNumber` EditText and convert it to a String.
*   **`if (searchVehicleNumber.isNotEmpty()) { ... } else { ... }`**: A simple validation check ensures that the user has entered some text before attempting to search. If the field is empty, a `Toast` message prompts the user.
*   **`readData(searchVehicleNumber)`**: If the input is valid, the `readData` function is called, passing the entered vehicle number.

#### **`readData` Function Details**

The core logic for fetching data from Firebase resides in this dedicated `readData` function.

*   **`database = FirebaseDatabase.getInstance().getReference("Vehicle Information")`**: This line initializes our `database` reference. It points to the root node where all vehicle information is stored. **Crucially, ensure `"Vehicle Information"` precisely matches the name of your root node in Firebase Realtime Database.** Incorrect spelling will lead to a crash or failure to find data.
*   **`.child(vehicleNumber)`**: We then specify a child node using the `vehicleNumber` provided by the user. In our data structure, each vehicle's details are stored under a unique `vehicleNumber` node.
*   **`.get()`**: This method is used to fetch the data at the specified database reference path once. Contrast this with `addValueEventListener` which listens for real-time changes. For a one-time retrieval like a search, `get()` is more efficient.
*   **`.addOnSuccessListener { dataSnapshot -> ... }`**: This listener is invoked if the data retrieval operation is successful.
    *   **`dataSnapshot.exists()`**: It's vital to check if any data actually exists at the requested path. If the vehicle number is invalid, `dataSnapshot.exists()` will return `false`.
    *   **`dataSnapshot.child("ownerName").value`**: If data exists, we extract individual fields (e.g., "ownerName", "vehicleBrand", "vehicleAudio") by navigating to their respective child paths within the `dataSnapshot` and retrieving their `value`. Again, **spelling must be exact** as it appears in your Firebase database.
    *   **`Toast.makeText(this, "Results Found", Toast.LENGTH_SHORT).show()`**: Provides user feedback.
    *   **`binding.searchVehicleNumber.text.clear()`**: Clears the input field after a successful search.
    *   **`ownerName.toString()`**: Values retrieved from `dataSnapshot` are of type `Any?` and must be converted to `String` before being displayed in a `TextView`.
*   **`.addOnFailureListener { ... }`**: This listener is triggered if the data retrieval operation fails (e.g., due to network issues or Firebase rules preventing access).

## 3. Running the Application

With all the code in place, it's time to test our data retrieval functionality.

1.  **Select the Client Module:** Since we implemented the `readData` functionality in the `client` module, ensure that the `client` module is selected in Android Studio's run configuration dropdown.
2.  **Run the App:** Click the "Run" button to deploy the application to an emulator or physical device.

Once the app launches:

*   Enter a vehicle number that you know exists in your Firebase Realtime Database (from your previous data storage operations).
*   Click the "Search" button.
*   If successful, you should see the owner name, vehicle brand, and vehicle audio displayed in their respective TextViews, along with a "Results Found" toast.
*   If you enter a non-existent vehicle number, a "Vehicle Number does not exist" toast will appear.
*   If you click search with an empty field, a "Please enter the vehicle number" toast will appear.

This concludes our "Read" operation for Firebase Realtime Database. You have successfully implemented a client-side data retrieval system.

## Conclusion

In this chapter, we explored the crucial "Read" operation within Firebase Realtime Database. We covered the necessary UI preparations, enabling View Binding, and, most importantly, the Kotlin logic to fetch data using `getReference()`, `child()`, and the `get()` method with success and failure listeners. This functionality is fundamental for any application interacting with a database, allowing users to access stored information.

In the upcoming chapters, we will continue expanding our CRUD operations by focusing on **Update** and **Delete** functionalities, further enhancing our data management capabilities. Stay tuned!