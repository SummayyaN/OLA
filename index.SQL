create database OLA_Data;
use OLA_Data;

SELECT * FROM ola_data.ola_dataset_csv_file;

SELECT COUNT(*) FROM ola_data.ola_dataset_csv_file;

DESCRIBE ola_data.ola_dataset_csv_file;

Rename table Ola_dataset_csv_file to Ola_rides;

#Data Cleaning - handling missing values in column customer_Ratings
UPDATE ola_rides
SET Customer_Rating = 0
WHERE Customer_Rating IS NULL;

SELECT * FROM ola_rides;

#Missing Driver Ratings -  handling missing values in column customer_Ratings
UPDATE ola_rides
SET Driver_Ratings = 0
WHERE Driver_Ratings IS NULL;

SELECT * FROM ola_rides;


# Remove Duplicate Bookings
SELECT Booking_ID, COUNT(*) FROM ola_rides GROUP BY Booking_ID HAVING COUNT(*) > 1;
SELECT * FROM ola_rides;

select count(*) from ola_rides;

#Standardize Text Values:
UPDATE ola_rides SET Booking_Status = LOWER(Booking_Status);
SELECT * FROM ola_rides;

SELECT Booking_Status, COUNT(*)
FROM ola_rides
GROUP BY Booking_Status;

#1. Retrieve All Successful Bookings
SELECT * FROM ola_rides WHERE Booking_Status = 'success';

#To find number of successful bookings
SELECT COUNT(*) AS total_successful_rides FROM ola_rides WHERE Booking_Status = 'Success';


#2. Find the average ride distance for each vehicle type:
SELECT Vehicle_Type, AVG(Ride_Distance) AS avg_distance FROM ola_rides GROUP BY Vehicle_Type;

#3. Total Cancelled Rides by Customers;
SELECT COUNT(*) FROM ola_rides WHERE Canceled_Rides_by_Customer IS NOT NULL;

SELECT Canceled_Rides_by_Customer, COUNT(*) AS total
FROM ola_rides
GROUP BY Canceled_Rides_by_Customer;

#4. Top 5 Customers by Number of Rides
SELECT Customer_ID, COUNT(*) AS total_rides FROM ola_rides GROUP BY Customer_ID ORDER BY total_rides DESC
LIMIT 5;


#5. Driver Cancellations (Personal + Car Issue)
SELECT DISTINCT Canceled_Rides_by_Driver FROM ola_rides;   #(Check actual values in the column)

SELECT COUNT(*) FROM ola_rides 
WHERE Canceled_Rides_by_Driver IS NOT NULL;   #count all rides cancelled by drivers.

SELECT Canceled_Rides_by_Driver, COUNT(*) AS total
FROM ola_rides
GROUP BY Canceled_Rides_by_Driver;

SELECT COUNT(*) FROM ola_rides WHERE Canceled_Rides_by_Driver = 'Personal & car related issue';


#6. Find the maximum and minimum driver ratings for Prime Sedan bookings:

SELECT * FROM ola_rides WHERE Vehicle_Type = 'Prime Sedan';
SELECT Driver_Ratings FROM ola_rides WHERE Vehicle_Type = 'Prime Sedan';

SELECT MAX(Driver_Ratings) AS max_rating, MIN(Driver_Ratings) AS min_rating
FROM ola_rides WHERE Vehicle_Type = 'Prime Sedan';

#7. Rides Paid Using UPI
SELECT COUNT(*) AS total_upi_rides FROM ola_rides WHERE Payment_Method = 'UPI';

SELECT Payment_Method, COUNT(*) AS total_rides FROM ola_rides GROUP BY Payment_Method
ORDER BY total_rides DESC;   #(Payment Method Comparison)

#8. Average Customer Rating Per Vehicle Type

SELECT Vehicle_Type, AVG(Customer_Rating) FROM ola_rides GROUP BY Vehicle_Type;

#9. Calculate the total booking value of rides completed successfully:
SELECT SUM(Booking_Value) AS total_revenue FROM ola_rides WHERE Booking_Status = 'success';

#10. List all incomplete rides along with the reason
SELECT DISTINCT Incomplete_Rides FROM ola_rides;
SELECT Booking_ID, Incomplete_Rides_Reason FROM ola_rides WHERE Incomplete_Rides = 'Yes';


