# BPMN Diagram: Room Reservation and Renting

Since standard Mermaid does not native support BPMN 2.0 primitives, we use a Flowchart with Subgraphs to represent Pools and Lanes.

```mermaid
graph TD
    subgraph Hotel_App [Hotel Web Application]
        subgraph Lane_Guest [Guest]
            StartBooking((Start Booking))
            SpecifyDate[Specify Date and Room Type]
            Registered{User Registered?}
            Register[Register]
            BookingProcess[[Booking Process]]
            ReviewBooking[Review Booking]
            BookingCompleted((Booking Completed))
            
            Arrival((Arrival))
            ProvideID[Provide Booking ID]
            
            Departure((Departure))
            RequestInvoice[Request Invoice]
            LeaveHotel((Leave Hotel))
        end

        subgraph Lane_System [System / Receptionist]
            RetrieveData[Retrieve User Data]
            GenCode[Generate Unique Booking Code]
            FindBooking[Find Booking]
            CheckIn[Check-in Guest]
            SettlePayment[Settle Payment]
            CheckCard[Check Payment via Card System]
            PrintInvoice[Print Invoice]
        end
    end

    StartBooking --> SpecifyDate
    SpecifyDate --> Registered
    Registered -- Yes --> RetrieveData
    Registered -- No --> Register
    Register --> BookingProcess
    RetrieveData --> BookingProcess
    BookingProcess --> GenCode
    GenCode --> BookingCompleted
    
    Arrival --> ProvideID
    ProvideID --> FindBooking
    FindBooking --> CheckIn
    
    Departure --> SettlePayment
    SettlePayment --> CheckCard
    CheckCard --> PrintInvoice
    PrintInvoice --> LeaveHotel
```

## Description
The diagram illustrates the flow for:
1.  **Room Reservation**: Guest interacts with the web app, registers if needed, and receives a booking code.
2.  **Check-in (Renting)**: Guest provides booking ID at arrival, receptionist finds booking and checks them in.
3.  **Check-out**: Guest settles payment, system checks card payment, and invoice is printed if requested.
