# Use Case Diagram, Scenarios, and User Stories

## Use Case Diagram

```mermaid
usecaseDiagram
    actor Guest
    actor Receptionist
    actor Manager
    actor PaymentSystem as "Payment System"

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

    Guest --> UC1
    Guest --> UC2
    Guest --> UC3
    Guest --> UC4
    
    Receptionist --> UC5
    Receptionist --> UC6
    Receptionist --> UC9
    
    Manager --> UC7
    
    UC1 ..> UC2 : <<include>>
    UC6 ..> UC8 : <<include>>
    UC6 ..> UC9 : <<extend>>
    UC8 -- PaymentSystem
```

## User Stories

1.  **US1**: As a **potential guest**, I want to **book a room** by specifying dates and room type so that I can secure my stay.
2.  **US2**: As a **new guest**, I want to **register** so that my details are saved for future bookings.
3.  **US3**: As a **registered guest**, I want my **data to be reused** so that the booking process is faster.
4.  **US4**: As a **guest**, I want to **change or cancel my booking** using my booking code so that I can adjust my plans.
5.  **US5**: As a **receptionist**, I want to **find a booking** using the booking ID so that I can quickly check-in guests.
6.  **US6**: As a **receptionist**, I want to **settle the payment** via card system so that the checkout process is completed.
7.  **US7**: As a **manager**, I want to **view monthly reports** so that I can analyse hotel performance.

## Use Case Scenario: Room Reservation

**Title**: Book a Room

**Actors**: Potential Guest

**Preconditions**: user is on the hotel website.

**Main Success Scenario**:
1.  Guest selects the Check-in and Check-out dates.
2.  Guest selects the type of room.
3.  System checks availability.
4.  System requests guest details.
    *   *Alternative*: If guest is already registered, they log in and details are auto-filled.
    *   *Alternative*: If guest is not registered, they provide name, contact info, etc.
5.  Guest confirms the booking details.
6.  System generates a unique **Booking Code**.
7.  System displays the Booking Code to the guest.

**Postconditions**: A new booking is created in the system, and the guest has a valid Booking Code.
