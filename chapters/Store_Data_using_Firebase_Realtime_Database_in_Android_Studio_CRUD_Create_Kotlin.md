# Store Data using Firebase Realtime Database in Android Studio ｜ CRUD - Create ｜ Kotlin

## Introduction to Firebase Realtime Database and the Vehicle Search App

Welcome to a new series focused on **CRUD (Create, Read, Update, Delete)** operations using Firebase Realtime Database in Android Studio. This chapter specifically delves into the **creation** of data.

Firebase Realtime Database is a cloud-hosted NoSQL database that lets you store and sync data between your users in real time. If you're new to Firebase Realtime Database concepts, previous tutorials on login and signup flows have covered the basics.

In this series, we will develop a **Vehicle Search App**. The core functionality allows users to input a car number and retrieve associated details such as the owner's name, vehicle brand, and RTO (Regional Transport Office) information – the place where the vehicle is registered.

## Architecting the Application: Client and Admin Modules

To demonstrate robust application architecture and ensure a clear separation of concerns, our Vehicle Search App will be structured into two distinct modules within a single Android project:

1.  **Client Module:** This module will be the user-facing application, primarily responsible for **reading** and displaying vehicle data. It represents the commercial app accessible to end-users.
2.  **Admin Module:** This module will be for administrative use, handling the **creation, updating, and deletion** of vehicle data. It's intended for staff only.

This modular approach prevents a single app from becoming overly complex by combining all functionalities. While the project is unified, each module functions as a separate app with its own `AndroidManifest.xml`, drawable and layout resources, and Gradle build configurations.

For this chapter, our focus will be entirely on the **Admin Module** as we explore how to create and store data.

## Project Setup in Android Studio

Let's begin by setting up our project structure.

1.  **Create the Main Project (Client Module):**
    *   Open Android Studio.
    *   Select **New Project**.
    *   Choose **Empty Views Activity**.
    *   Name the project `CRUD_Realtime`. This will serve as our Client Module initially.
    *   Click **Finish**.

2.  **Create the Admin Module:**
    *   Once the main project is loaded, navigate to `File > New > New Module`.
    *   Select **Android Library**.
    *   Name the module `CRUD_Realtime_Admin`.
    *   Choose **Empty Views Activity** if prompted for an activity template.
    *   Click **Next** and then **Finish**.

    Now, your project structure will show two modules: `app` (our client module) and `CRUD_Realtime_Admin` (our admin module).

## Prerequisites for Admin Module

Before diving into data storage logic, let's configure some essential prerequisites for the `CRUD_Realtime_Admin` module.

### Defining Colors and Themes

Modify the color and theme definitions to establish a consistent look and feel for the Admin module.

1.  **`colors.xml`:**
    *   Open `CRUD_Realtime_Admin/src/main/res/values/colors.xml`.
    *   Add a new color:
        ```xml
        <color name="green">#4FA853</color>
        ```

2.  **`themes.xml`:**
    *   Open `CRUD_Realtime_Admin/src/main/res/values/themes.xml`.
    *   Uncomment the lines for `colorPrimary`, `colorPrimaryVariant`, and `statusBarColor` and set them to `@color/green` to apply a green theme to the Admin module.
        ```xml
        <!-- Base application theme for Admin module. -->
        <style name="Theme.CRUD_Realtime_Admin" parent="Theme.MaterialComponents.DayNight.NoActionBar">
            <!-- Primary brand color. -->
            <item name="colorPrimary">@color/green</item>
            <item name="colorPrimaryVariant">@color/green</item>
            <item name="colorOnPrimary">@color/white</item>
            <!-- Secondary brand color. -->
            <item name="colorSecondary">@color/teal_200</item>
            <item name="colorSecondaryVariant">@color/teal_700</item>
            <item name="colorOnSecondary">@color/black</item>
            <!-- Status bar color. -->
            <item name="android:statusBarColor">@color/green</item>
            <!-- Customize your theme here. -->
        </style>
        ```

### Enabling View Binding

View Binding is a feature that allows you to more easily write code that interacts with views.

1.  Open the `build.gradle (Module: CRUD_Realtime_Admin)` file.
2.  Inside the `android` block, add the `buildFeatures` block:
    ```gradle
    android {
        // ...
        buildFeatures {
            viewBinding = true
        }
        // ...
    }
    ```
3.  Click **Sync Now** to apply the changes.

### Adding Drawable Resources

We'll add a custom drawable for `EditText` borders.

1.  Right-click on the `drawable` folder inside `CRUD_Realtime_Admin/src/main/res`.
2.  Select `New > Drawable Resource File`.
3.  Name the file `green_border.xml`.
4.  Set the root element to `shape`.
5.  Add the following XML code:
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
    This creates a rectangle shape with a 2dp green stroke and rounded corners (30dp radius).

## Connecting to Firebase Realtime Database

Now, let's connect our Android project to Firebase. We'll connect both modules to the *same* Firebase project.

1.  Go to `Tools > Firebase` in Android Studio.
2.  In the Firebase Assistant panel, select **Realtime Database**.
3.  Click on **Connect to Firebase**.
4.  When prompted, choose the **`app` (client module)** first and click **OK**.
5.  It will ask you to create or connect to a Firebase project. Choose to create a new one or connect to an existing one. Keep the default name or choose a suitable name for your project.
6.  Follow the instructions in the browser to complete the Firebase project setup and connect your Android app.
7.  Once connected, return to Android Studio. The Firebase Assistant will show "Connected" and "1 of 2 modules connected."
8.  Click on "Connect to Firebase" again. This time, select the **`CRUD_Realtime_Admin` (admin module)** and click **OK**.
9.  Choose the *same* Firebase project you just connected to.
10. Click **Connect**. Both modules should now be connected.

### Adding Realtime Database Dependencies

Back in the Firebase Assistant, click on **Add the Realtime Database to your app**.

1.  When prompted, select the **`app` (client module)** first and accept the changes.
2.  Repeat the step, selecting the **`CRUD_Realtime_Admin` (admin module)** this time and accept the changes.

This ensures that both modules have the necessary Firebase Realtime Database dependencies added to their respective `build.gradle` files.

### Setting Up Database in Firebase Console

1.  Go to the [Firebase Console](https://console.firebase.google.com/) and select your project.
2.  In the left-hand navigation, click on **Realtime Database**.
3.  Click **Create database**.
4.  Choose a location (e.g., `us-central1`).
5.  Select **Start in locked mode** for security, but for development purposes, you might temporarily switch rules to allow reads/writes (e.g., `".read": true, ".write": true`) in the `Rules` tab. **Remember to secure your rules before deploying a production app!**
6.  Click **Enable**. You should now see an empty database.

## Designing the User Interface for Data Creation

We will design two simple layouts for the Admin Module.

### `activity_main.xml` (Admin Module)

This activity will serve as a simple entry point for the Admin app, featuring an "Upload" button to navigate to the data creation screen.

1.  Open `CRUD_Realtime_Admin/src/main/res/layout/activity_main.xml`.
2.  Add a `Button` with the ID `main_upload`.
    ```xml
    <?xml version="1.0" encoding="utf-8"?>
    <LinearLayout xmlns:android="http://schemas.android.com/apk/res/android"
        xmlns:app="http://schemas.android.com/apk/res-auto"
        xmlns:tools="http://schemas.android.com/tools"
        android:layout_width="match_parent"
        android:layout_height="match_parent"
        android:orientation="vertical"
        android:gravity="center"
        android:padding="16dp"
        tools:context=".MainActivity">

        <Button
            android:id="@+id/main_upload"
            android:layout_width="match_parent"
            android:layout_height="wrap_content"
            android:text="Upload Vehicle Data"
            android:backgroundTint="@color/green"
            android:textColor="@android:color/white"
            android:padding="12dp"
            android:layout_marginBottom="16dp"/>

        <!-- Other buttons for Update, Delete would go here -->

    </LinearLayout>
    ```

### `activity_upload.xml` (Admin Module)

This is the core UI for data input. It will contain four `EditText` fields and a `Save` button.

1.  Open `CRUD_Realtime_Admin/src/main/res/layout/activity_upload.xml`.
2.  Add the following `EditText` fields and a `Button`, applying the `green_border` drawable to the `EditText` elements for a custom look.

    ```xml
    <?xml version="1.0" encoding="utf-8"?>
    <LinearLayout xmlns:android="http://schemas.android.com/apk/res/android"
        xmlns:app="http://schemas.android.com/apk/res-auto"
        xmlns:tools="http://schemas.android.com/tools"
        android:layout_width="match_parent"
        android:layout_height="match_parent"
        android:orientation="vertical"
        android:gravity="center_horizontal"
        android:padding="16dp"
        android:background="#F0F0F0"
        tools:context=".UploadActivity">

        <TextView
            android:layout_width="wrap_content"
            android:layout_height="wrap_content"
            android:text="Upload Vehicle Information"
            android:textSize="24sp"
            android:textStyle="bold"
            android:textColor="@color/green"
            android:layout_marginBottom="32dp"/>

        <EditText
            android:id="@+id/uploadOwnerName"
            android:layout_width="match_parent"
            android:layout_height="50dp"
            android:hint="Owner Name"
            android:paddingStart="16dp"
            android:paddingEnd="16dp"
            android:background="@drawable/green_border"
            android:layout_marginBottom="16dp"
            android:inputType="textPersonName"/>

        <EditText
            android:id="@+id/uploadVehicleBrand"
            android:layout_width="match_parent"
            android:layout_height="50dp"
            android:hint="Vehicle Brand"
            android:paddingStart="16dp"
            android:paddingEnd="16dp"
            android:background="@drawable/green_border"
            android:layout_marginBottom="16dp"
            android:inputType="text"/>

        <EditText
            android:id="@+id/uploadVehicleRTO"
            android:layout_width="match_parent"
            android:layout_height="50dp"
            android:hint="Vehicle RTO (e.g., Mumbai)"
            android:paddingStart="16dp"
            android:paddingEnd="16dp"
            android:background="@drawable/green_border"
            android:layout_marginBottom="16dp"
            android:inputType="text"/>

        <EditText
            android:id="@+id/uploadVehicleNumber"
            android:layout_width="match_parent"
            android:layout_height="50dp"
            android:hint="Vehicle Number (e.g., MH01AB1234)"
            android:paddingStart="16dp"
            android:paddingEnd="16dp"
            android:background="@drawable/green_border"
            android:layout_marginBottom="32dp"
            android:inputType="textCapCharacters"/>

        <Button
            android:id="@+id/saveButton"
            android:layout_width="match_parent"
            android:layout_height="wrap_content"
            android:text="Save Data"
            android:backgroundTint="@color/green"
            android:textColor="@android:color/white"
            android:padding="12dp"/>

    </LinearLayout>
    ```

## Implementing Data Storage Logic

This section covers the Kotlin code required to handle UI interactions, define data structures, and interact with Firebase Realtime Database.

### Creating the Data Class (`VehicleData.kt`)

A data class is essential to model the structure of the data we want to store in Firebase.

1.  Right-click on your package name (e.g., `com.example.crud_realtime_admin`) in the Admin module.
2.  Select `New > Kotlin Class/File`.
3.  Choose `Data class` and name it `VehicleData`.
4.  Define the properties corresponding to your `EditText` fields. All properties are `String?` to allow for nullable values.

    ```kotlin
    package com.example.crud_realtime_admin

    data class VehicleData(
        val ownerName: String? = null,
        val vehicleBrand: String? = null,
        val vehicleRTO: String? = null,
        val vehicleNumber: String? = null
    )
    ```

### `MainActivity.kt` (Admin Module)

This activity handles navigation to the `UploadActivity`.

```kotlin
package com.example.crud_realtime_admin

import android.content.Intent
import androidx.appcompat.app.AppCompatActivity
import android.os.Bundle
import com.example.crud_realtime_admin.databinding.ActivityMainBinding

class MainActivity : AppCompatActivity() {

    private lateinit var binding: ActivityMainBinding

    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        binding = ActivityMainBinding.inflate(layoutInflater)
        setContentView(binding.root)

        // Set up click listener for the upload button
        binding.mainUpload.setOnClickListener {
            val intent = Intent(this@MainActivity, UploadActivity::class.java)
            startActivity(intent)
            finish() // Finish MainActivity to prevent going back to it after upload
        }
    }
}
```

### `UploadActivity.kt` (Admin Module)

This is where the core logic for storing data in Firebase resides.

1.  **Initialize View Binding and Database Reference:**
    ```kotlin
    package com.example.crud_realtime_admin

    import android.content.Intent
    import androidx.appcompat.app.AppCompatActivity
    import android.os.Bundle
    import android.widget.Toast
    import com.example.crud_realtime_admin.databinding.ActivityUploadBinding
    import com.google.firebase.database.DatabaseReference
    import com.google.firebase.database.FirebaseDatabase

    class UploadActivity : AppCompatActivity() {

        private lateinit var binding: ActivityUploadBinding
        private lateinit var databaseReference: DatabaseReference

        override fun onCreate(savedInstanceState: Bundle?) {
            super.onCreate(savedInstanceState)
            binding = ActivityUploadBinding.inflate(layoutInflater)
            setContentView(binding.root)

            // Initialize database reference
            databaseReference = FirebaseDatabase.getInstance().getReference("Vehicle Information")

            // Set up save button click listener
            binding.saveButton.setOnClickListener {
                // ... (rest of the logic below)
            }
        }
    }
    ```
    *   `databaseReference = FirebaseDatabase.getInstance().getReference("Vehicle Information")`: This line initializes the `DatabaseReference` pointing to a root node named "Vehicle Information" in your Firebase Realtime Database. All our vehicle data will be stored under this path.

2.  **Retrieve User Input and Create Data Object:**
    Inside the `binding.saveButton.setOnClickListener` block:
    ```kotlin
    val ownerName = binding.uploadOwnerName.text.toString()
    val vehicleBrand = binding.uploadVehicleBrand.text.toString()
    val vehicleRTO = binding.uploadVehicleRTO.text.toString()
    val vehicleNumber = binding.uploadVehicleNumber.text.toString()

    // Create a VehicleData object
    val vehicleData = VehicleData(ownerName, vehicleBrand, vehicleRTO, vehicleNumber)
    ```
    *   We retrieve the text from each `EditText` and convert it to a `String`.
    *   A `VehicleData` object is then instantiated with these collected inputs.

3.  **Store Data in Firebase:**
    Still inside the `setOnClickListener` block, add the following logic:
    ```kotlin
    databaseReference.child(vehicleNumber).setValue(vehicleData)
        .addOnSuccessListener {
            // Data successfully stored
            binding.uploadOwnerName.text.clear()
            binding.uploadVehicleBrand.text.clear()
            binding.uploadVehicleRTO.text.clear()
            binding.uploadVehicleNumber.text.clear()
            Toast.makeText(this, "Saved", Toast.LENGTH_SHORT).show()
            val intent = Intent(this@UploadActivity, MainActivity::class.java)
            startActivity(intent)
            finish() // Return to MainActivity
        }
        .addOnFailureListener {
            // Data failed to store
            Toast.makeText(this, "Failed", Toast.LENGTH_SHORT).show()
        }
    ```
    *   `databaseReference.child(vehicleNumber)`: This is crucial. It creates a *child node* under "Vehicle Information" where the name of the child node is the `vehicleNumber`.
        *   **Important:** The child node should always be **unique**. Since vehicle numbers are inherently unique, they serve as an excellent choice for a unique child key. If you don't have a naturally unique identifier, Firebase can generate a random unique ID using `push()`.
    *   `.setValue(vehicleData)`: This command uploads the `vehicleData` object to the specified child node. Firebase automatically converts the `VehicleData` object into a JSON-like structure.
    *   `.addOnSuccessListener`: This listener executes if the data storage operation is successful.
        *   It clears all `EditText` fields.
        *   Displays a "Saved" toast message.
        *   Navigates back to `MainActivity`, finishing `UploadActivity`.
    *   `.addOnFailureListener`: This listener executes if the data storage operation fails, displaying a "Failed" toast.

## Running and Testing the Application

1.  In Android Studio, ensure that the **`CRUD_Realtime_Admin` module** is selected in the run configuration dropdown (next to the play button).
2.  Click the **Run** button.

**Testing Steps:**

1.  The app will launch showing the `MainActivity` of the Admin module with an "Upload Vehicle Data" button.
2.  Click the **Upload Vehicle Data** button. This will take you to the `UploadActivity`.
3.  Fill in all the details in the `EditText` fields (Owner Name, Vehicle Brand, Vehicle RTO, Vehicle Number).
    *   Example: Owner Name: "Android Knowledge", Brand: "Maruti Suzuki", RTO: "Mumbai", Number: "MH01AB1234".
4.  Click the **Save Data** button.
5.  You should see a "Saved" toast message, and the app will navigate back to `MainActivity`.
6.  **Verify in Firebase Console:**
    *   Go to your Firebase Console, navigate to Realtime Database.
    *   You should now see a root node named **"Vehicle Information"**.
    *   Inside "Vehicle Information," there will be a child node named after the vehicle number you entered (e.g., "MH01AB1234").
    *   Expand this child node, and you will see the `ownerName`, `vehicleBrand`, `vehicleNumber`, and `vehicleRTO` as key-value pairs, exactly as defined in your `VehicleData` class.

Congratulations! You have successfully stored data in Firebase Realtime Database.

## Conclusion and Next Steps

In this chapter, we meticulously covered the process of setting up an Android project with multiple modules, connecting to Firebase Realtime Database, designing the UI for data input, and implementing the Kotlin logic to **create and store** vehicle data. The key takeaway is the use of unique child nodes to organize data effectively within the database structure.

In the next chapter, we will shift our focus to the **Client Module** and learn how to **read and display** the data that we have just stored, bringing the "Read" part of our CRUD series to life. Stay tuned for more updates and tutorials!