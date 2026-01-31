# Domain and Sequence Diagrams

## Domain Diagram (Class Diagram)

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

## Sequence Diagram: Room Reservation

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
