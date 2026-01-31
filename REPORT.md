# Hotel Reservation System Lab Report

## 1. Introduction
This report details the architectural and functional design for the Hotel Reservation System. It includes the Business Process Model and Notation (BPMN), Use Case analysis, Domain Modeling, Sequence Diagram, and Unit Test implementation for the core triangle validation logic.

## 2. BPMN Diagram: Room Reservation and Renting
The business process covers the entire guest lifecycle from initial booking to departure.

### Assumptions
- **User Registration**: The process splits based on whether the user is already registered.
- **Payment**: Payment is handled by an external card system.

```mermaid
bpmn
    pool("Hotel Web Application")
        lane("Guest")
            start_event("Start Booking")
            task("Specify Date and Room Type")
            exclusive_gateway("User Registered?")
            task("Register")
            sub_process("Booking Process")
            task("Review Booking")
            end_event("Booking Completed")
            
            start_event("Arrival")
            task("Provide Booking ID")
            
            start_event("Departure")
            task("Request Invoice")
            end_event("Leave Hotel")

        lane("System/Receptionist")
            task("Retrieve User Data")
            task("Generate Unique Booking Code")
            task("Find Booking")
            task("Check-in Guest")
            task("Settle Payment")
            task("Check Payment via Card System")
            task("Print Invoice")

    flow(start_event("Start Booking"), task("Specify Date and Room Type"))
    flow(task("Specify Date and Room Type"), exclusive_gateway("User Registered?"))
    flow(exclusive_gateway("User Registered?"), task("Retrieving User Data"), "Yes")
    flow(exclusive_gateway("User Registered?"), task("Register"), "No")
    flow(task("Register"), sub_process("Booking Process"))
    flow(task("Retrieving User Data"), sub_process("Booking Process"))
    flow(sub_process("Booking Process"), task("Generate Unique Booking Code"))
    flow(task("Generate Unique Booking Code"), end_event("Booking Completed"))
    
    flow(start_event("Arrival"), task("Provide Booking ID"))
    flow(task("Provide Booking ID"), task("Find Booking"))
    flow(task("Find Booking"), task("Check-in Guest"))
    
    flow(start_event("Departure"), task("Settle Payment"))
    flow(task("Settle Payment"), task("Check Payment via Card System"))
    flow(task("Check Payment via Card System"), task("Print Invoice"))
    flow(task("Print Invoice"), end_event("Leave Hotel"))
```

## 3. Use Case Diagram and Analysis
The system identifies four primary actors: Guest, Receptionist, Manager, and the External Payment System.

### Use Case Diagram

```mermaid
usecaseDiagram
    actor "Guest" as g
    actor "Receptionist" as r
    actor "Manager" as m
    actor "Payment System" as ps

    package "Hotel Reservation System" {
        usecase "Book Room" as UC1
        usecase "Register" as UC2
        usecase "Change Booking" as UC3
        usecase "Cancel Booking" as UC4
        usecase "Check-in" as UC5
        usecase "Check-out" as UC6
        usecase "Generate Monthly Report" as UC7
        usecase "Processing Payment" as UC8
        usecase "Print Invoice" as UC9
    }

    g --> UC1
    g --> UC2
    g --> UC3
    g --> UC4
    
    r --> UC5
    r --> UC6
    r --> UC9
    
    m --> UC7
    
    UC1 ..> UC2 : <<include>> (if new)
    UC6 ..> UC8 : <<include>>
    UC6 ..> UC9 : <<extend>>
    UC8 -- ps
```

### User Stories
1.  **As a potential guest**, I want to book a room by specifying data and room type to secure my accommodation.
2.  **As a guest**, I want to register my details so that I don't have to re-enter them for future bookings.
3.  **As a registered guest**, I want the system to recall my data to speed up the booking process.
4.  **As a guest**, I want to use my booking code to change or cancel my reservation if my plans change.
5.  **As a receptionist**, I want to look up bookings by ID to expedite the check-in process.
6.  **As a manager**, I want to generate monthly reports to monitor hotel performance.

## 4. Domain and Sequence Diagrams
The domain model represents the static structure, while the sequence diagram models the dynamic behavior of the reservation process.

### Domain Model

```mermaid
classDiagram
    class Hotel {
    }
    
    class Room {
        +int roomNumber
        +boolean isOccupied
    }
    
    class RoomType {
        +string name
        +int capacity
        +string description
    }
    
    class Booking {
        +string bookingCode
        +Date startDate
        +Date endDate
        +string status
    }
    
    class Guest {
        +string name
        +string email
        +boolean isRegistered
    }
    
    class Invoice {
        +float amount
        +Date date
    }
    
    class PaymentSystem {
        +processPayment(amount)
    }

    Hotel "1" -- "*" Room : contains
    Room "*" -- "1" RoomType : has type
    Booking "*" -- "1" Room : reserves
    Booking "*" -- "1" Guest : made by
    Invoice "1" -- "1" Booking : generated for
    PaymentSystem ..> Invoice : settles
```

### Sequence Diagram: Reservation Flow

```mermaid
sequenceDiagram
    participant Guest
    participant Website
    participant System
    participant Database

    Guest->>Website: Select Date and Room Type
    Website->>System: Check Availability
    System->>Database: Query Available Rooms
    Database-->>System: Return Availability
    System-->>Website: Show Available Rooms
    
    Website->>Guest: Request Details / Login
    alt Registered User
        Guest->>Website: Login
        Website->>System: Fetch User Data
        System-->>Website: User Data
    else New User
        Guest->>Website: Enter Registration Details
        Website->>System: Register User
        System->>Database: Save New User
    end
    
    Guest->>Website: Confirm Booking
    Website->>System: Create Booking
    System->>System: Generate Booking Code
    System->>Database: Save Booking (Code, Dates, Details)
    Database-->>System: Confirmation
    System-->>Website: Booking Successful + Code
    Website-->>Guest: Display Booking Code
```

## 5. Unit Tests (Triangle Function)
As required, a function to verify if three variables can form a triangle has been implemented (`triangle.py`) along with comprehensive unit tests (`test_triangle.py`).

### Implementation
The function checks for:
- **Type Safety**: Ensures inputs are numbers.
- **Value Constraints**: Ensures strictly positive values.
- **Triangle Inequality**: `a + b > c`, `a + c > b`, and `b + c > a`.

### Test Cases
- **Valid Triangles**: (3, 4, 5), Equilateral (5, 5, 5), Isosceles (5, 5, 8).
- **Invalid Triangles**: Sum of two sides equals third (1, 2, 3), sum less than third (1, 1, 3).
- **Edge Cases**: Zero values (0, 0, 0), Negative values (-1, 2, 3).
- **Type Errors**: Strings, None.

All tests passed successfully.
