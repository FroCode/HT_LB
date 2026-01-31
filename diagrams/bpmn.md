# BPMN Diagram: Room Reservation and Renting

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

## Description
The BPMN diagram illustrates the flow for:
1.  **Room Reservation**: Guest interacts with the web app, registers if needed, and receives a booking code.
2.  **Check-in (Renting)**: Guest provides booking ID at arrival, receptionist finds booking and checks them in.
3.  **Check-out**: Guest settles payment, system checks card payment, and invoice is printed if requested.
