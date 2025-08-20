# CRUD using Firebase Realtime Database in Android Studio using Kotlin ｜ Create, Read, Update, Delete

Welcome to this comprehensive guide on implementing Create, Read, Update, and Delete (CRUD) operations using Firebase Realtime Database within an Android Studio project, leveraging the power of Kotlin. This chapter is part of a series designed to equip you with the skills to build robust data-driven applications. We will explore a practical example: a "Vehicle Search App" that manages car details.

## 1. Introduction: Understanding the Project Scope

In this project, we'll build a "Vehicle Search App" where users can input a car number to retrieve its details such as the owner's name, vehicle brand, and RTO (Regional Transport Office) information. A key architectural decision for this application is to implement a **client-admin module** separation.

### 1.1 Client-Admin Module Architecture

To ensure a logical and secure separation of concerns, our project will consist of two distinct modules within a single Android Studio project:

- **Admin Module:** This module will handle data creation, updating, and deletion. It's intended for staff or administrators who manage the vehicle data.
- **Client Module:** This module will primarily focus on reading and displaying data. It's designed for end-users who only need to search and view vehicle information.

This approach prevents end-users from having unnecessary permissions to modify data, making the application more secure and maintainable.

## 2. Project Setup and Prerequisites

Before diving into the CRUD operations, we need to set up our Android Studio project and connect it to Firebase Realtime Database.

### 2.1 Creating the Project and Modules

1.  **Create the Client Module (Main Project):**

    - Open Android Studio and create a new project.
    - Select "Empty Views Activity."
    - Name the project `CRUD_Realtime_Client` (or simply `CRUD_Realtime`). This will serve as our **Client Module**.
    - Click "Finish."

2.  **Create the Admin Module:**

    - Once the main project is created, go to `File` > `New` > `New Module...`.
    - Select "Empty Views Activity."
    - Name the module `CRUD_Realtime_Admin`.
    - Click "Next" and then "Finish."

    You will now have one project with two app modules: `app` (Client) and `CRUD_Realtime_Admin` (Admin). Each module will have its own `AndroidManifest.xml`, `res` folder, and `build.gradle` file, allowing for separate package names and configurations.

### 2.2 Connecting to Firebase Realtime Database

Firebase connection is crucial. We will connect both modules to the same Firebase project.

1.  **Access Firebase Assistant:** Go to `Tools` > `Firebase`.
2.  **Select Realtime Database:** In the Firebase Assistant pane, click on "Realtime Database."
3.  **Connect Client Module:**
    - Click "Connect to Firebase."
    - When prompted, choose the `app` module (your client module).
    - Follow the on-screen instructions to create a new Firebase project or select an existing one. Keep the suggested project name or rename it as desired.
    - Click "Connect."
4.  **Connect Admin Module:**

    - Back in Android Studio, the Firebase Assistant will indicate "1 of 2 modules connected."
    - Click on the "Connect to Firebase" option again.
    - This time, choose the `CRUD_Realtime_Admin` module.
    - Select the _same_ Firebase project you connected the client module to.
    - Click "Connect."

    Both modules should now be connected to your Firebase project.

5.  **Add Realtime Database Dependency:**

    - In the Firebase Assistant, click on "Add the Realtime Database to your app."
    - Choose the `app` module first and accept the changes.
    - Repeat the step, choosing the `CRUD_Realtime_Admin` module and accept the changes.

    This adds the necessary Firebase Realtime Database SDK dependencies to both modules' `build.gradle` files.

6.  **Set Up Database in Firebase Console:**
    - Go to your Firebase console (console.firebase.google.com).
    - Navigate to the "Realtime Database" section.
    - Click "Create database."
    - Follow the instructions, choosing a location and starting in "test mode" for initial development (remember to set up proper security rules for production).

### 2.3 Module-Specific Prerequisites (View Binding, Colors, Themes, Drawables)

We'll set up common UI enhancements and necessary configurations for both modules. **These steps should be performed for both the `app` (Client) module and the `CRUD_Realtime_Admin` module.**

#### 2.3.1 Enable View Binding

View Binding simplifies UI interaction by generating binding classes for your XML layouts.

- **For both `app` (Client) and `CRUD_Realtime_Admin` modules:**

  - Open the `build.gradle (Module: app)` and `build.gradle (Module: CRUD_Realtime_Admin)` files.
  - Inside the `android { ... }` block, add the following:

  ```gradle
  buildFeatures {
      viewBinding true
  }
  ```

  - Click "Sync Now" to apply changes.

#### 2.3.2 Define Custom Colors

We'll add a consistent green color for our app's theme.

- **For both `app` (Client) and `CRUD_Realtime_Admin` modules:**

  - Go to `res/values/colors.xml`.
  - Add the following color definition:

  ```xml
  <color name="green">#4FA853</color>
  ```

#### 2.3.3 Update Application Themes

To apply our custom color, we'll update the `themes.xml` file.

- **For both `app` (Client) and `CRUD_Realtime_Admin` modules:**

  - Go to `res/values/themes.xml`.
  - Modify the theme to use our `green` color:

  ```xml
  <style name="Theme.YourApp" parent="Theme.MaterialComponents.DayNight.NoActionBar">
      <!-- Primary brand color -->
      <item name="colorPrimary">@color/green</item>
      <item name="colorPrimaryVariant">@color/green</item>
      <item name="colorOnPrimary">@color/white</item>
      <!-- Status bar color -->
      <item name="android:statusBarColor">@color/green</item>
      <!-- Customize your theme here. -->
  </style>
  ```

#### 2.3.4 Create Custom Drawable for Borders

To make our `EditText` fields look better, we'll create a reusable green border drawable.

- **For both `app` (Client) and `CRUD_Realtime_Admin` modules:**

  - Right-click on the `res/drawable` folder.
  - Select `New` > `Drawable Resource File`.
  - Name it `green_border`.
  - Set the root element to `shape`.
  - Click "OK."
  - Open `green_border.xml` and add the following code:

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

#### 2.3.5 Add Background Image

For aesthetic purposes, a background image will be used. Ensure you have an appropriate image (e.g., `bg.xml` or `bg.png`) in your `res/drawable` folder. This will be applied directly in XML layouts.

## 3. Creating Data (Admin Module)

This section focuses on enabling administrators to create and store new vehicle information in the Firebase Realtime Database. All development for this feature will take place within the `CRUD_Realtime_Admin` module.

### 3.1 Designing the User Interface

We need two main activities for data creation: `MainActivity` (Admin) to navigate to the upload screen, and `UploadActivity` to input and save data.

#### 3.1.1 `activity_main.xml` (Admin Module - Initial State)

This layout will contain a button to navigate to the `UploadActivity`. This XML will be updated in subsequent sections to include buttons for Update and Delete.

```xml
<!-- activity_main.xml in CRUD_Realtime_Admin module -->
<LinearLayout
    xmlns:android="http://schemas.android.com/apk/res/android"
    xmlns:tools="http://schemas.android.com/tools"
    android:layout_width="match_parent"
    android:layout_height="match_parent"
    android:orientation="vertical"
    android:gravity="center"
    android:background="@drawable/bg"
    tools:context=".MainActivity">

    <LinearLayout
        android:layout_width="match_parent"
        android:layout_height="wrap_content"
        android:orientation="horizontal"
        android:gravity="center"
        android:padding="16dp">

        <Button
            android:id="@+id/mainUpload"
            android:layout_width="0dp"
            android:layout_weight="1"
            android:layout_height="wrap_content"
            android:text="Upload Data"
            android:layout_marginEnd="8dp" />

        <!-- Placeholders for Update and Delete buttons will be added here later -->
    </LinearLayout>
</LinearLayout>
```

#### 3.1.2 `activity_upload.xml` (Admin Module)

This layout will contain `EditText` fields for vehicle details and a "Save" button.

```xml
<!-- activity_upload.xml in CRUD_Realtime_Admin module -->
<LinearLayout
    xmlns:android="http://schemas.android.com/apk/res/android"
    xmlns:tools="http://schemas.android.com/tools"
    android:layout_width="match_parent"
    android:layout_height="match_parent"
    android:orientation="vertical"
    android:gravity="center"
    android:padding="16dp"
    android:background="@drawable/bg"
    tools:context=".UploadActivity">

    <EditText
        android:id="@+id/uploadOwnerName"
        android:layout_width="match_parent"
        android:layout_height="wrap_content"
        android:hint="Owner Name"
        android:background="@drawable/green_border"
        android:padding="12dp"
        android:layout_marginBottom="10dp" />

    <EditText
        android:id="@+id/uploadVehicleBrand"
        android:layout_width="match_parent"
        android:layout_height="wrap_content"
        android:hint="Vehicle Brand"
        android:background="@drawable/green_border"
        android:padding="12dp"
        android:layout_marginBottom="10dp" />

    <EditText
        android:id="@+id/uploadVehicleRTO"
        android:layout_width="match_parent"
        android:layout_height="wrap_content"
        android:hint="Vehicle RTO"
        android:background="@drawable/green_border"
        android:padding="12dp"
        android:layout_marginBottom="10dp" />

    <EditText
        android:id="@+id/uploadVehicleNumber"
        android:layout_width="match_parent"
        android:layout_height="wrap_content"
        android:hint="Vehicle Number"
        android:background="@drawable/green_border"
        android:padding="12dp"
        android:layout_marginBottom="20dp" />

    <Button
        android:id="@+id/saveButton"
        android:layout_width="wrap_content"
        android:layout_height="wrap_content"
        android:text="Save Data" />

</LinearLayout>
```

### 3.2 Defining the Data Structure: `VehicleData` Data Class

Before storing data, we need a data class to represent the structure of our vehicle information. This data class will be used across Create, Read, Update, and Delete operations.

- **Create `VehicleData.kt`:**

  - Right-click on your `CRUD_Realtime_Admin` module's package name.
  - Select `New` > `Kotlin Class/File`.
  - Choose "Data class" and name it `VehicleData`.
  - Define the properties:

  ```kotlin
  package com.example.crud_realtime_admin // Replace with your actual package name

  data class VehicleData(
      val ownerName: String? = null,
      val vehicleBrand: String? = null,
      val vehicleRTO: String? = null,
      val vehicleNumber: String? = null
  )
  ```

  The `?` makes the properties nullable, and `= null` provides a default value, which is useful when Firebase deserializes data.

### 3.3 Implementing the Logic

Now, let's write the Kotlin code to handle navigation and data saving.

#### 3.3.1 `MainActivity.kt` (Admin Module - Initial State)

This activity will set up View Binding and handle the click event for the "Upload" button. This file will be updated in subsequent sections.

```kotlin
package com.example.crud_realtime_admin // Replace with your actual package name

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

        binding.mainUpload.setOnClickListener {
            val intent = Intent(this@MainActivity, UploadActivity::class.java)
            startActivity(intent)
            // finish() // Optional: Consider if you want to allow returning to main
        }
    }
}
```

#### 3.3.2 `UploadActivity.kt` (Admin Module)

This is where the core logic for saving data to Firebase Realtime Database resides.

```kotlin
package com.example.crud_realtime_admin // Replace with your actual package name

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

        // Initialize DatabaseReference
        // The path "vehicleInformation" will be the root node for our data in Firebase
        databaseReference = FirebaseDatabase.getInstance().getReference("vehicleInformation")

        binding.saveButton.setOnClickListener {
            val ownerName = binding.uploadOwnerName.text.toString()
            val vehicleBrand = binding.uploadVehicleBrand.text.toString()
            val vehicleRTO = binding.uploadVehicleRTO.text.toString()
            val vehicleNumber = binding.uploadVehicleNumber.text.toString()

            if (vehicleNumber.isNotEmpty()) {
                val vehicleData = VehicleData(ownerName, vehicleBrand, vehicleRTO, vehicleNumber)

                // Use vehicleNumber as the unique child key
                databaseReference.child(vehicleNumber).setValue(vehicleData)
                    .addOnSuccessListener {
                        Toast.makeText(this, "Data Saved Successfully", Toast.LENGTH_SHORT).show()
                        // Clear EditText fields after successful save
                        binding.uploadOwnerName.text.clear()
                        binding.uploadVehicleBrand.text.clear()
                        binding.uploadVehicleRTO.text.clear()
                        binding.uploadVehicleNumber.text.clear()

                        // Navigate back to MainActivity
                        val intent = Intent(this@UploadActivity, MainActivity::class.java)
                        startActivity(intent)
                        finish()
                    }
                    .addOnFailureListener { e ->
                        Toast.makeText(this, "Failed to Save Data: ${e.message}", Toast.LENGTH_SHORT).show()
                    }
            } else {
                Toast.makeText(this, "Vehicle Number cannot be empty", Toast.LENGTH_SHORT).show()
            }
        }
    }
}
```

When you run the `CRUD_Realtime_Admin` module, you can enter vehicle details, click "Save," and observe the data appearing in your Firebase Realtime Database console under the "vehicleInformation" node, with each vehicle number as a unique child.

## 4. Reading Data (Client Module)

This section details how to retrieve and display data from Firebase Realtime Database. This functionality will be implemented in the `app` (Client) module, allowing users to search for and view vehicle details.

### 4.1 Prerequisites (Client Module)

Ensure that all common prerequisites (View Binding, Colors, Themes, Drawables, Background Image) mentioned in Section 2.3 are applied to your `app` (Client) module.

### 4.2 Designing the User Interface: `activity_main.xml` (Client Module)

The main activity for the client module will feature an `EditText` for searching by vehicle number, a search button, and `TextView` elements to display the retrieved details.

```xml
<!-- activity_main.xml in 'app' (Client) module -->
<androidx.constraintlayout.widget.ConstraintLayout
    xmlns:android="http://schemas.android.com/apk/res/android"
    xmlns:app="http://schemas.android.com/apk/res-auto"
    xmlns:tools="http://schemas.android.com/tools"
    android:layout_width="match_parent"
    android:layout_height="match_parent"
    android:background="@drawable/bg"
    tools:context=".MainActivity">

    <EditText
        android:id="@+id/searchVehicleNumber"
        android:layout_width="0dp"
        android:layout_height="wrap_content"
        android:hint="Enter Vehicle Number"
        android:background="@drawable/green_border"
        android:padding="12dp"
        android:layout_marginStart="24dp"
        android:layout_marginEnd="8dp"
        android:layout_marginTop="32dp"
        app:layout_constraintEnd_toStartOf="@+id/searchButton"
        app:layout_constraintStart_toStartOf="parent"
        app:layout_constraintTop_toTopOf="parent" />

    <Button
        android:id="@+id/searchButton"
        android:layout_width="wrap_content"
        android:layout_height="wrap_content"
        android:text="Search"
        android:layout_marginEnd="24dp"
        app:layout_constraintBottom_toBottomOf="@+id/searchVehicleNumber"
        app:layout_constraintEnd_toEndOf="parent"
        app:layout_constraintTop_toTopOf="@+id/searchVehicleNumber" />

    <LinearLayout
        android:id="@+id/dataDisplayLayout"
        android:layout_width="0dp"
        android:layout_height="wrap_content"
        android:orientation="vertical"
        android:layout_marginTop="32dp"
        android:padding="16dp"
        android:background="@drawable/green_border"
        app:layout_constraintEnd_toEndOf="@+id/searchButton"
        app:layout_constraintStart_toStartOf="@+id/searchVehicleNumber"
        app:layout_constraintTop_toBottomOf="@+id/searchVehicleNumber">

        <!-- Owner Name -->
        <LinearLayout
            android:layout_width="match_parent"
            android:layout_height="wrap_content"
            android:orientation="horizontal"
            android:layout_marginBottom="8dp">
            <TextView
                android:layout_width="wrap_content"
                android:layout_height="wrap_content"
                android:text="Owner Name: "
                android:textStyle="bold" />
            <TextView
                android:id="@+id/readOwnerName"
                android:layout_width="wrap_content"
                android:layout_height="wrap_content" />
        </LinearLayout>
        <View
            android:layout_width="match_parent"
            android:layout_height="1dp"
            android:background="@color/green"
            android:layout_marginBottom="8dp" />

        <!-- Vehicle Brand -->
        <LinearLayout
            android:layout_width="match_parent"
            android:layout_height="wrap_content"
            android:orientation="horizontal"
            android:layout_marginBottom="8dp">
            <TextView
                android:layout_width="wrap_content"
                android:layout_height="wrap_content"
                android:text="Vehicle Brand: "
                android:textStyle="bold" />
            <TextView
                android:id="@+id/readVehicleBrand"
                android:layout_width="wrap_content"
                android:layout_height="wrap_content" />
        </LinearLayout>
        <View
            android:layout_width="match_parent"
            android:layout_height="1dp"
            android:background="@color/green"
            android:layout_marginBottom="8dp" />

        <!-- Vehicle RTO -->
        <LinearLayout
            android:layout_width="match_parent"
            android:layout_height="wrap_content"
            android:orientation="horizontal"
            android:layout_marginBottom="8dp">
            <TextView
                android:layout_width="wrap_content"
                android:layout_height="wrap_content"
                android:text="Vehicle RTO: "
                android:textStyle="bold" />
            <TextView
                android:id="@+id/readVehicleRTO"
                android:layout_width="wrap_content"
                android:layout_height="wrap_content" />
        </LinearLayout>

    </LinearLayout>

</androidx.constraintlayout.widget.ConstraintLayout>
```

### 4.3 Implementing the Logic: `MainActivity.kt` (Client Module)

This activity will handle user input, query Firebase, and display the retrieved data.

```kotlin
package com.example.crud_realtime_client // Replace with your actual package name

import androidx.appcompat.app.AppCompatActivity
import android.os.Bundle
import android.widget.Toast
import com.example.crud_realtime_client.databinding.ActivityMainBinding
import com.google.firebase.database.DatabaseReference
import com.google.firebase.database.FirebaseDatabase

class MainActivity : AppCompatActivity() {

    private lateinit var binding: ActivityMainBinding
    private lateinit var databaseReference: DatabaseReference

    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        binding = ActivityMainBinding.inflate(layoutInflater)
        setContentView(binding.root)

        // Initialize DatabaseReference (same path as used for writing)
        databaseReference = FirebaseDatabase.getInstance().getReference("vehicleInformation")

        binding.searchButton.setOnClickListener {
            val searchVehicleNumber = binding.searchVehicleNumber.text.toString()

            if (searchVehicleNumber.isNotEmpty()) {
                readData(searchVehicleNumber)
            } else {
                Toast.makeText(this, "Please enter a vehicle number", Toast.LENGTH_SHORT).show()
            }
        }
    }

    private fun readData(vehicleNumber: String) {
        databaseReference.child(vehicleNumber).get().addOnSuccessListener { dataSnapshot ->
            if (dataSnapshot.exists()) {
                // Data exists for the given vehicle number
                val ownerName = dataSnapshot.child("ownerName").value.toString()
                val vehicleBrand = dataSnapshot.child("vehicleBrand").value.toString()
                val vehicleRTO = dataSnapshot.child("vehicleRTO").value.toString()

                binding.readOwnerName.text = ownerName
                binding.readVehicleBrand.text = vehicleBrand
                binding.readVehicleRTO.text = vehicleRTO
                binding.searchVehicleNumber.text.clear() // Clear search field

                Toast.makeText(this, "Results Found", Toast.LENGTH_SHORT).show()
            } else {
                // Data does not exist
                Toast.makeText(this, "Vehicle Number does not exist", Toast.LENGTH_SHORT).show()
                // Clear displayed data if no result found
                binding.readOwnerName.text = ""
                binding.readVehicleBrand.text = ""
                binding.readVehicleRTO.text = ""
            }
        }.addOnFailureListener { e ->
            Toast.makeText(this, "Failed to retrieve data: ${e.message}", Toast.LENGTH_SHORT).show()
        }
    }
}
```

When you run the `app` (Client) module, you can input a vehicle number (that you previously created using the Admin module) and click "Search" to see its details displayed.

## 5. Updating Data (Admin Module)

This section explains how to modify existing vehicle data in the Firebase Realtime Database. This functionality is also part of the `CRUD_Realtime_Admin` module.

### 5.1 Prerequisites (Admin Module)

Ensure that all common prerequisites (View Binding, Colors, Themes, Drawables, Background Image) are applied to your `CRUD_Realtime_Admin` module. The `VehicleData` data class from the "Create" section will also be used here.

### 5.2 Designing the User Interface

We need an `UpdateActivity` where administrators can input a reference vehicle number and new values for other details.

#### 5.2.1 `activity_main.xml` (Admin Module - Updated for Update)

We'll add an "Update Data" button to the main activity. This is an update to the `activity_main.xml` previously defined in Section 3.1.1.

```xml
<!-- activity_main.xml in CRUD_Realtime_Admin module (updated for Update) -->
<LinearLayout
    xmlns:android="http://schemas.android.com/apk/res/android"
    xmlns:tools="http://schemas.android.com/tools"
    android:layout_width="match_parent"
    android:layout_height="match_parent"
    android:orientation="vertical"
    android:gravity="center"
    android:background="@drawable/bg"
    tools:context=".MainActivity">

    <LinearLayout
        android:layout_width="match_parent"
        android:layout_height="wrap_content"
        android:orientation="horizontal"
        android:gravity="center"
        android:padding="16dp">

        <Button
            android:id="@+id/mainUpload"
            android:layout_width="0dp"
            android:layout_weight="1"
            android:layout_height="wrap_content"
            android:text="Upload Data"
            android:layout_marginEnd="8dp" />

        <Button
            android:id="@+id/mainUpdate"
            android:layout_width="0dp"
            android:layout_weight="1"
            android:layout_height="wrap_content"
            android:text="Update Data"
            android:layout_marginEnd="8dp" />

        <!-- Placeholder for Delete button will be added here later -->
    </LinearLayout>
</LinearLayout>
```

#### 5.2.2 `activity_update.xml` (Admin Module)

This layout will have `EditText` fields for the reference vehicle number and the updatable fields, along with an "Update" button. Note that `vehicleNumber` is used only for reference and will not be directly updated as it serves as the unique key.

```xml
<!-- activity_update.xml in CRUD_Realtime_Admin module -->
<LinearLayout
    xmlns:android="http://schemas.android.com/apk/res/android"
    xmlns:tools="http://schemas.android.com/tools"
    android:layout_width="match_parent"
    android:layout_height="match_parent"
    android:orientation="vertical"
    android:gravity="center"
    android:padding="16dp"
    android:background="@drawable/bg"
    tools:context=".UpdateActivity">

    <EditText
        android:id="@+id/referenceVehicleNumber"
        android:layout_width="match_parent"
        android:layout_height="wrap_content"
        android:hint="Reference Vehicle Number (e.g., MH1234)"
        android:background="@drawable/green_border"
        android:padding="12dp"
        android:layout_marginBottom="20dp" />

    <EditText
        android:id="@+id/updateOwnerName"
        android:layout_width="match_parent"
        android:layout_height="wrap_content"
        android:hint="New Owner Name"
        android:background="@drawable/green_border"
        android:padding="12dp"
        android:layout_marginBottom="10dp" />

    <EditText
        android:id="@+id/updateVehicleBrand"
        android:layout_width="match_parent"
        android:layout_height="wrap_content"
        android:hint="New Vehicle Brand"
        android:background="@drawable/green_border"
        android:padding="12dp"
        android:layout_marginBottom="10dp" />

    <EditText
        android:id="@+id/updateVehicleRTO"
        android:layout_width="match_parent"
        android:layout_height="wrap_content"
        android:hint="New Vehicle RTO"
        android:background="@drawable/green_border"
        android:padding="12dp"
        android:layout_marginBottom="20dp" />

    <Button
        android:id="@+id/updateButton"
        android:layout_width="wrap_content"
        android:layout_height="wrap_content"
        android:text="Update Data" />

</LinearLayout>
```

### 5.3 Implementing the Logic

We'll extend `MainActivity.kt` for navigation and create `UpdateActivity.kt` for the update logic.

#### 5.3.1 `MainActivity.kt` (Admin Module - Updated for Update)

This is an update to the `MainActivity.kt` previously defined in Section 3.3.1. It now includes navigation for the "Update" button.

```kotlin
package com.example.crud_realtime_admin // Replace with your actual package name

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

        binding.mainUpload.setOnClickListener {
            val intent = Intent(this@MainActivity, UploadActivity::class.java)
            startActivity(intent)
        }

        binding.mainUpdate.setOnClickListener {
            val intent = Intent(this@MainActivity, UpdateActivity::class.java)
            startActivity(intent)
        }
    }
}
```

#### 5.3.2 `UpdateActivity.kt` (Admin Module)

This activity handles retrieving user input for updates and sending it to Firebase.

```kotlin
package com.example.crud_realtime_admin // Replace with your actual package name

import android.content.Intent
import androidx.appcompat.app.AppCompatActivity
import android.os.Bundle
import android.widget.Toast
import com.example.crud_realtime_admin.databinding.ActivityUpdateBinding
import com.google.firebase.database.DatabaseReference
import com.google.firebase.database.FirebaseDatabase

class UpdateActivity : AppCompatActivity() {

    private lateinit var binding: ActivityUpdateBinding
    private lateinit var databaseReference: DatabaseReference

    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        binding = ActivityUpdateBinding.inflate(layoutInflater)
        setContentView(binding.root)

        databaseReference = FirebaseDatabase.getInstance().getReference("vehicleInformation")

        binding.updateButton.setOnClickListener {
            val referenceVehicleNumber = binding.referenceVehicleNumber.text.toString()
            val newOwnerName = binding.updateOwnerName.text.toString()
            val newVehicleBrand = binding.updateVehicleBrand.text.toString()
            val newVehicleRTO = binding.updateVehicleRTO.text.toString()

            if (referenceVehicleNumber.isNotEmpty()) {
                updateData(referenceVehicleNumber, newOwnerName, newVehicleBrand, newVehicleRTO)
            } else {
                Toast.makeText(this, "Please enter a reference vehicle number", Toast.LENGTH_SHORT).show()
            }
        }
    }

    private fun updateData(vehicleNumber: String, ownerName: String, vehicleBrand: String, vehicleRTO: String) {
        val vehicleUpdates = mapOf<String, Any>(
            "ownerName" to ownerName,
            "vehicleBrand" to vehicleBrand,
            "vehicleRTO" to vehicleRTO
            // Do NOT update 'vehicleNumber' itself as it's the key
        )

        databaseReference.child(vehicleNumber).updateChildren(vehicleUpdates)
            .addOnSuccessListener {
                Toast.makeText(this, "Data Updated Successfully", Toast.LENGTH_SHORT).show()
                // Clear fields after update
                binding.referenceVehicleNumber.text.clear()
                binding.updateOwnerName.text.clear()
                binding.updateVehicleBrand.text.clear()
                binding.updateVehicleRTO.text.clear()
                // Optionally navigate back
                val intent = Intent(this@UpdateActivity, MainActivity::class.java)
                startActivity(intent)
                finish()
            }
            .addOnFailureListener { e ->
                Toast.makeText(this, "Failed to update data: ${e.message}", Toast.LENGTH_SHORT).show()
            }
    }
}
```

When running the `CRUD_Realtime_Admin` module, you can now click "Update Data," enter a vehicle number that already exists, provide new details for owner name, brand, or RTO, and click "Update" to modify the data in Firebase.

## 6. Deleting Data (Admin Module)

This final section covers how to remove existing vehicle data from your Firebase Realtime Database. This functionality is part of the `CRUD_Realtime_Admin` module and completes the CRUD cycle.

### 6.1 Prerequisites (Admin Module)

Ensure that all common prerequisites (View Binding, Colors, Themes, Drawables, Background Image) are applied to your `CRUD_Realtime_Admin` module.

### 6.2 Designing the User Interface

We need a `DeleteActivity` where administrators can specify which vehicle record to delete.

#### 6.2.1 `activity_main.xml` (Admin Module - Final Update for Delete)

Add a "Delete Data" button to the main activity. This is the final state of the `activity_main.xml` in the Admin module.

```xml
<!-- activity_main.xml in CRUD_Realtime_Admin module (final state) -->
<LinearLayout
    xmlns:android="http://schemas.android.com/apk/res/android"
    xmlns:tools="http://schemas.android.com/tools"
    android:layout_width="match_parent"
    android:layout_height="match_parent"
    android:orientation="vertical"
    android:gravity="center"
    android:background="@drawable/bg"
    tools:context=".MainActivity">

    <LinearLayout
        android:layout_width="match_parent"
        android:layout_height="wrap_content"
        android:orientation="horizontal"
        android:gravity="center"
        android:padding="16dp">

        <Button
            android:id="@+id/mainUpload"
            android:layout_width="0dp"
            android:layout_weight="1"
            android:layout_height="wrap_content"
            android:text="Upload Data"
            android:layout_marginEnd="8dp" />

        <Button
            android:id="@+id/mainUpdate"
            android:layout_width="0dp"
            android:layout_weight="1"
            android:layout_height="wrap_content"
            android:text="Update Data"
            android:layout_marginEnd="8dp" />

        <Button
            android:id="@+id/mainDelete"
            android:layout_width="0dp"
            android:layout_weight="1"
            android:layout_height="wrap_content"
            android:text="Delete Data" />
    </LinearLayout>
</LinearLayout>
```

#### 6.2.2 `activity_delete.xml` (Admin Module)

This simple layout will contain an `EditText` for the vehicle number to delete and a "Delete" button.

```xml
<!-- activity_delete.xml in CRUD_Realtime_Admin module -->
<LinearLayout
    xmlns:android="http://schemas.android.com/apk/res/android"
    xmlns:tools="http://schemas.android.com/tools"
    android:layout_width="match_parent"
    android:layout_height="match_parent"
    android:orientation="vertical"
    android:gravity="center"
    android:padding="16dp"
    android:background="@drawable/bg"
    tools:context=".DeleteActivity">

    <EditText
        android:id="@+id/deleteVehicleNumber"
        android:layout_width="match_parent"
        android:layout_height="wrap_content"
        android:hint="Enter Vehicle Number to Delete"
        android:background="@drawable/green_border"
        android:padding="12dp"
        android:layout_marginBottom="20dp" />

    <Button
        android:id="@+id/deleteButton"
        android:layout_width="wrap_content"
        android:layout_height="wrap_content"
        android:text="Delete Data" />

</LinearLayout>
```

### 6.3 Implementing the Logic

We'll add navigation for the "Delete" button in `MainActivity.kt` and implement the deletion logic in `DeleteActivity.kt`.

#### 6.3.1 `MainActivity.kt` (Admin Module - Final Update for Delete)

This is the final state of the `MainActivity.kt` in the Admin module, including navigation for all three operations.

```kotlin
package com.example.crud_realtime_admin // Replace with your actual package name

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

        binding.mainUpload.setOnClickListener {
            val intent = Intent(this@MainActivity, UploadActivity::class.java)
            startActivity(intent)
        }

        binding.mainUpdate.setOnClickListener {
            val intent = Intent(this@MainActivity, UpdateActivity::class.java)
            startActivity(intent)
        }

        binding.mainDelete.setOnClickListener {
            val intent = Intent(this@MainActivity, DeleteActivity::class.java)
            startActivity(intent)
        }
    }
}
```

#### 6.3.2 `DeleteActivity.kt` (Admin Module)

This activity handles taking the vehicle number and sending a command to Firebase to remove that specific child node.

```kotlin
package com.example.crud_realtime_admin // Replace with your actual package name

import android.content.Intent
import androidx.appcompat.app.AppCompatActivity
import android.os.Bundle
import android.widget.Toast
import com.example.crud_realtime_admin.databinding.ActivityDeleteBinding
import com.google.firebase.database.DatabaseReference
import com.google.firebase.database.FirebaseDatabase

class DeleteActivity : AppCompatActivity() {

    private lateinit var binding: ActivityDeleteBinding
    private lateinit var databaseReference: DatabaseReference

    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        binding = ActivityDeleteBinding.inflate(layoutInflater)
        setContentView(binding.root)

        databaseReference = FirebaseDatabase.getInstance().getReference("vehicleInformation")

        binding.deleteButton.setOnClickListener {
            val vehicleNumberToDelete = binding.deleteVehicleNumber.text.toString()

            if (vehicleNumberToDelete.isNotEmpty()) {
                deleteData(vehicleNumberToDelete)
            } else {
                Toast.makeText(this, "Please enter the vehicle number to delete", Toast.LENGTH_SHORT).show()
            }
        }
    }

    private fun deleteData(vehicleNumber: String) {
        databaseReference.child(vehicleNumber).removeValue()
            .addOnSuccessListener {
                Toast.makeText(this, "Data Deleted Successfully", Toast.LENGTH_SHORT).show()
                binding.deleteVehicleNumber.text.clear() // Clear field after deletion
                // Optionally navigate back
                val intent = Intent(this@DeleteActivity, MainActivity::class.java)
                startActivity(intent)
                finish()
            }
            .addOnFailureListener { e ->
                Toast.makeText(this, "Failed to delete data: ${e.message}", Toast.LENGTH_SHORT).show()
            }
    }
}
```

When running the `CRUD_Realtime_Admin` module, you can now click "Delete Data," enter an existing vehicle number, and click "Delete" to remove that entire vehicle record from your Firebase Realtime Database.

## 7. Conclusion

This chapter has provided a comprehensive walkthrough of implementing CRUD operations (Create, Read, Update, Delete) using Firebase Realtime Database in Android Studio with Kotlin. You've learned how to:

- Set up a multi-module Android project for client and admin functionalities.
- Connect your Android application to Firebase Realtime Database.
- Design user interfaces and define data structures for vehicle information.
- Implement logic to store new data, retrieve existing data, update specific fields of a record, and delete entire records.

By following this guide, you now have a foundational understanding of building data-driven Android applications with Firebase. Remember that for production environments, securing your Firebase Realtime Database with proper security rules is crucial. Experiment with these concepts, and continue to explore the vast capabilities of Firebase for your Android development needs.
