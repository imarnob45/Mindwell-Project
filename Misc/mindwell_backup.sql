/*M!999999\- enable the sandbox mode */ 
-- MariaDB dump 10.19-12.0.2-MariaDB, for Win64 (AMD64)
--
-- Host: localhost    Database: mindwell
-- ------------------------------------------------------
-- Server version	12.0.2-MariaDB

/*!40101 SET @OLD_CHARACTER_SET_CLIENT=@@CHARACTER_SET_CLIENT */;
/*!40101 SET @OLD_CHARACTER_SET_RESULTS=@@CHARACTER_SET_RESULTS */;
/*!40101 SET @OLD_COLLATION_CONNECTION=@@COLLATION_CONNECTION */;
/*!40101 SET NAMES utf8mb4 */;
/*!40103 SET @OLD_TIME_ZONE=@@TIME_ZONE */;
/*!40103 SET TIME_ZONE='+00:00' */;
/*!40014 SET @OLD_UNIQUE_CHECKS=@@UNIQUE_CHECKS, UNIQUE_CHECKS=0 */;
/*!40014 SET @OLD_FOREIGN_KEY_CHECKS=@@FOREIGN_KEY_CHECKS, FOREIGN_KEY_CHECKS=0 */;
/*!40101 SET @OLD_SQL_MODE=@@SQL_MODE, SQL_MODE='NO_AUTO_VALUE_ON_ZERO' */;
/*M!100616 SET @OLD_NOTE_VERBOSITY=@@NOTE_VERBOSITY, NOTE_VERBOSITY=0 */;

--
-- Table structure for table `ai_chat_logs`
--

DROP TABLE IF EXISTS `ai_chat_logs`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!40101 SET character_set_client = utf8mb4 */;
CREATE TABLE `ai_chat_logs` (
  `Chat_ID` int(11) NOT NULL AUTO_INCREMENT,
  `User_ID` int(11) NOT NULL,
  `Sender` enum('User','AI') NOT NULL,
  `Message_Content` text NOT NULL,
  `Timestamp` datetime DEFAULT current_timestamp(),
  `Context_Type` enum('Booking','General_Query','Support') DEFAULT 'General_Query',
  PRIMARY KEY (`Chat_ID`),
  KEY `fk_chat_user` (`User_ID`),
  CONSTRAINT `fk_chat_user` FOREIGN KEY (`User_ID`) REFERENCES `users` (`User_ID`) ON DELETE CASCADE
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_uca1400_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `ai_chat_logs`
--

LOCK TABLES `ai_chat_logs` WRITE;
/*!40000 ALTER TABLE `ai_chat_logs` DISABLE KEYS */;
set autocommit=0;
/*!40000 ALTER TABLE `ai_chat_logs` ENABLE KEYS */;
UNLOCK TABLES;
commit;

--
-- Table structure for table `appointment_resources`
--

DROP TABLE IF EXISTS `appointment_resources`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!40101 SET character_set_client = utf8mb4 */;
CREATE TABLE `appointment_resources` (
  `Appointment_ID` int(11) NOT NULL,
  `Resource_Name` varchar(255) NOT NULL,
  PRIMARY KEY (`Appointment_ID`,`Resource_Name`),
  CONSTRAINT `fk_res_appt` FOREIGN KEY (`Appointment_ID`) REFERENCES `appointments` (`Appointment_ID`) ON DELETE CASCADE
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_uca1400_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `appointment_resources`
--

LOCK TABLES `appointment_resources` WRITE;
/*!40000 ALTER TABLE `appointment_resources` DISABLE KEYS */;
set autocommit=0;
/*!40000 ALTER TABLE `appointment_resources` ENABLE KEYS */;
UNLOCK TABLES;
commit;

--
-- Table structure for table `appointments`
--

DROP TABLE IF EXISTS `appointments`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!40101 SET character_set_client = utf8mb4 */;
CREATE TABLE `appointments` (
  `Appointment_ID` int(11) NOT NULL AUTO_INCREMENT,
  `Client_ID` int(11) NOT NULL,
  `Slot_ID` int(11) NOT NULL,
  `Plan_ID` int(11) DEFAULT NULL,
  `Status` enum('Scheduled','Completed','Cancelled') DEFAULT 'Scheduled',
  PRIMARY KEY (`Appointment_ID`),
  UNIQUE KEY `Slot_ID` (`Slot_ID`),
  KEY `fk_appt_client` (`Client_ID`),
  KEY `fk_appt_plan` (`Plan_ID`),
  CONSTRAINT `fk_appt_client` FOREIGN KEY (`Client_ID`) REFERENCES `clients` (`Client_ID`) ON DELETE CASCADE,
  CONSTRAINT `fk_appt_plan` FOREIGN KEY (`Plan_ID`) REFERENCES `therapy_plans` (`Plan_ID`),
  CONSTRAINT `fk_appt_slot` FOREIGN KEY (`Slot_ID`) REFERENCES `available_slots` (`Slot_ID`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_uca1400_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `appointments`
--

LOCK TABLES `appointments` WRITE;
/*!40000 ALTER TABLE `appointments` DISABLE KEYS */;
set autocommit=0;
/*!40000 ALTER TABLE `appointments` ENABLE KEYS */;
UNLOCK TABLES;
commit;

--
-- Table structure for table `available_slots`
--

DROP TABLE IF EXISTS `available_slots`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!40101 SET character_set_client = utf8mb4 */;
CREATE TABLE `available_slots` (
  `Slot_ID` int(11) NOT NULL AUTO_INCREMENT,
  `Counselor_ID` int(11) NOT NULL,
  `Start_Time` time NOT NULL,
  `End_Time` time NOT NULL,
  `Date` date NOT NULL,
  `Is_booked` tinyint(1) DEFAULT 0,
  PRIMARY KEY (`Slot_ID`),
  KEY `fk_slot_counselor` (`Counselor_ID`),
  CONSTRAINT `fk_slot_counselor` FOREIGN KEY (`Counselor_ID`) REFERENCES `counselors` (`Counselor_ID`) ON DELETE CASCADE
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_uca1400_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `available_slots`
--

LOCK TABLES `available_slots` WRITE;
/*!40000 ALTER TABLE `available_slots` DISABLE KEYS */;
set autocommit=0;
/*!40000 ALTER TABLE `available_slots` ENABLE KEYS */;
UNLOCK TABLES;
commit;

--
-- Table structure for table `clients`
--

DROP TABLE IF EXISTS `clients`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!40101 SET character_set_client = utf8mb4 */;
CREATE TABLE `clients` (
  `Client_ID` int(11) NOT NULL AUTO_INCREMENT,
  `User_ID` int(11) NOT NULL,
  `Insurance_ID` varchar(50) DEFAULT NULL,
  PRIMARY KEY (`Client_ID`),
  UNIQUE KEY `User_ID` (`User_ID`),
  CONSTRAINT `fk_client_user` FOREIGN KEY (`User_ID`) REFERENCES `users` (`User_ID`) ON DELETE CASCADE
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_uca1400_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `clients`
--

LOCK TABLES `clients` WRITE;
/*!40000 ALTER TABLE `clients` DISABLE KEYS */;
set autocommit=0;
/*!40000 ALTER TABLE `clients` ENABLE KEYS */;
UNLOCK TABLES;
commit;

--
-- Table structure for table `counselor_specializations`
--

DROP TABLE IF EXISTS `counselor_specializations`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!40101 SET character_set_client = utf8mb4 */;
CREATE TABLE `counselor_specializations` (
  `Counselor_ID` int(11) NOT NULL,
  `Specialization` varchar(100) NOT NULL,
  PRIMARY KEY (`Counselor_ID`,`Specialization`),
  CONSTRAINT `fk_spec_counselor` FOREIGN KEY (`Counselor_ID`) REFERENCES `counselors` (`Counselor_ID`) ON DELETE CASCADE
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_uca1400_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `counselor_specializations`
--

LOCK TABLES `counselor_specializations` WRITE;
/*!40000 ALTER TABLE `counselor_specializations` DISABLE KEYS */;
set autocommit=0;
/*!40000 ALTER TABLE `counselor_specializations` ENABLE KEYS */;
UNLOCK TABLES;
commit;

--
-- Table structure for table `counselors`
--

DROP TABLE IF EXISTS `counselors`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!40101 SET character_set_client = utf8mb4 */;
CREATE TABLE `counselors` (
  `Counselor_ID` int(11) NOT NULL AUTO_INCREMENT,
  `User_ID` int(11) NOT NULL,
  `License_No` varchar(50) NOT NULL,
  `Avg_Rating` float DEFAULT 0,
  PRIMARY KEY (`Counselor_ID`),
  UNIQUE KEY `User_ID` (`User_ID`),
  CONSTRAINT `fk_counselor_user` FOREIGN KEY (`User_ID`) REFERENCES `users` (`User_ID`) ON DELETE CASCADE
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_uca1400_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `counselors`
--

LOCK TABLES `counselors` WRITE;
/*!40000 ALTER TABLE `counselors` DISABLE KEYS */;
set autocommit=0;
/*!40000 ALTER TABLE `counselors` ENABLE KEYS */;
UNLOCK TABLES;
commit;

--
-- Table structure for table `journals`
--

DROP TABLE IF EXISTS `journals`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!40101 SET character_set_client = utf8mb4 */;
CREATE TABLE `journals` (
  `Client_ID` int(11) NOT NULL,
  `Log_Timestamp` datetime NOT NULL,
  `Entry_Text` longtext DEFAULT NULL,
  PRIMARY KEY (`Client_ID`,`Log_Timestamp`),
  CONSTRAINT `fk_journal_client` FOREIGN KEY (`Client_ID`) REFERENCES `clients` (`Client_ID`) ON DELETE CASCADE
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_uca1400_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `journals`
--

LOCK TABLES `journals` WRITE;
/*!40000 ALTER TABLE `journals` DISABLE KEYS */;
set autocommit=0;
/*!40000 ALTER TABLE `journals` ENABLE KEYS */;
UNLOCK TABLES;
commit;

--
-- Table structure for table `mood_logs`
--

DROP TABLE IF EXISTS `mood_logs`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!40101 SET character_set_client = utf8mb4 */;
CREATE TABLE `mood_logs` (
  `Client_ID` int(11) NOT NULL,
  `Log_Timestamp` datetime NOT NULL,
  `Mood_Score` int(11) DEFAULT NULL CHECK (`Mood_Score` between 1 and 10),
  `Note` text DEFAULT NULL,
  PRIMARY KEY (`Client_ID`,`Log_Timestamp`),
  CONSTRAINT `fk_mood_client` FOREIGN KEY (`Client_ID`) REFERENCES `clients` (`Client_ID`) ON DELETE CASCADE
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_uca1400_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `mood_logs`
--

LOCK TABLES `mood_logs` WRITE;
/*!40000 ALTER TABLE `mood_logs` DISABLE KEYS */;
set autocommit=0;
/*!40000 ALTER TABLE `mood_logs` ENABLE KEYS */;
UNLOCK TABLES;
commit;

--
-- Table structure for table `notifications`
--

DROP TABLE IF EXISTS `notifications`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!40101 SET character_set_client = utf8mb4 */;
CREATE TABLE `notifications` (
  `Notification_ID` int(11) NOT NULL AUTO_INCREMENT,
  `User_ID` int(11) NOT NULL,
  `Content` text NOT NULL,
  `Type` varchar(50) DEFAULT NULL,
  `Time` datetime DEFAULT current_timestamp(),
  `Is_Read` tinyint(1) DEFAULT 0,
  PRIMARY KEY (`Notification_ID`),
  KEY `fk_notif_user` (`User_ID`),
  CONSTRAINT `fk_notif_user` FOREIGN KEY (`User_ID`) REFERENCES `users` (`User_ID`) ON DELETE CASCADE
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_uca1400_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `notifications`
--

LOCK TABLES `notifications` WRITE;
/*!40000 ALTER TABLE `notifications` DISABLE KEYS */;
set autocommit=0;
/*!40000 ALTER TABLE `notifications` ENABLE KEYS */;
UNLOCK TABLES;
commit;

--
-- Table structure for table `panic_logs`
--

DROP TABLE IF EXISTS `panic_logs`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!40101 SET character_set_client = utf8mb4 */;
CREATE TABLE `panic_logs` (
  `Client_ID` int(11) NOT NULL,
  `Log_Timestamp` datetime NOT NULL,
  `Trigger_Cause` varchar(255) DEFAULT NULL,
  `Note` text DEFAULT NULL,
  PRIMARY KEY (`Client_ID`,`Log_Timestamp`),
  CONSTRAINT `fk_panic_client` FOREIGN KEY (`Client_ID`) REFERENCES `clients` (`Client_ID`) ON DELETE CASCADE
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_uca1400_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `panic_logs`
--

LOCK TABLES `panic_logs` WRITE;
/*!40000 ALTER TABLE `panic_logs` DISABLE KEYS */;
set autocommit=0;
/*!40000 ALTER TABLE `panic_logs` ENABLE KEYS */;
UNLOCK TABLES;
commit;

--
-- Table structure for table `payments`
--

DROP TABLE IF EXISTS `payments`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!40101 SET character_set_client = utf8mb4 */;
CREATE TABLE `payments` (
  `Payment_ID` int(11) NOT NULL AUTO_INCREMENT,
  `Appointment_ID` int(11) NOT NULL,
  `Amount` decimal(10,2) NOT NULL,
  `Payment_Method` varchar(50) NOT NULL,
  `Payment_Date` timestamp NULL DEFAULT current_timestamp(),
  `Payment_Status` enum('Pending','Completed','Failed','Refunded') DEFAULT 'Pending',
  PRIMARY KEY (`Payment_ID`),
  UNIQUE KEY `Appointment_ID` (`Appointment_ID`),
  CONSTRAINT `fk_payment_appt` FOREIGN KEY (`Appointment_ID`) REFERENCES `appointments` (`Appointment_ID`) ON DELETE CASCADE
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_uca1400_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `payments`
--

LOCK TABLES `payments` WRITE;
/*!40000 ALTER TABLE `payments` DISABLE KEYS */;
set autocommit=0;
/*!40000 ALTER TABLE `payments` ENABLE KEYS */;
UNLOCK TABLES;
commit;

--
-- Table structure for table `reviews`
--

DROP TABLE IF EXISTS `reviews`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!40101 SET character_set_client = utf8mb4 */;
CREATE TABLE `reviews` (
  `Review_ID` int(11) NOT NULL AUTO_INCREMENT,
  `Counselor_ID` int(11) NOT NULL,
  `Client_ID` int(11) NOT NULL,
  `Rating` int(11) DEFAULT NULL CHECK (`Rating` between 1 and 5),
  `Comment` text DEFAULT NULL,
  `Created_At` datetime DEFAULT current_timestamp(),
  PRIMARY KEY (`Review_ID`),
  KEY `fk_review_counselor` (`Counselor_ID`),
  KEY `fk_review_client` (`Client_ID`),
  CONSTRAINT `fk_review_client` FOREIGN KEY (`Client_ID`) REFERENCES `clients` (`Client_ID`),
  CONSTRAINT `fk_review_counselor` FOREIGN KEY (`Counselor_ID`) REFERENCES `counselors` (`Counselor_ID`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_uca1400_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `reviews`
--

LOCK TABLES `reviews` WRITE;
/*!40000 ALTER TABLE `reviews` DISABLE KEYS */;
set autocommit=0;
/*!40000 ALTER TABLE `reviews` ENABLE KEYS */;
UNLOCK TABLES;
commit;

--
-- Table structure for table `test_results`
--

DROP TABLE IF EXISTS `test_results`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!40101 SET character_set_client = utf8mb4 */;
CREATE TABLE `test_results` (
  `Result_ID` int(11) NOT NULL AUTO_INCREMENT,
  `Client_ID` int(11) NOT NULL,
  `Test_Type` varchar(100) DEFAULT NULL,
  `Result_Date` date DEFAULT NULL,
  `Score_Data` longtext CHARACTER SET utf8mb4 COLLATE utf8mb4_bin DEFAULT NULL CHECK (json_valid(`Score_Data`)),
  PRIMARY KEY (`Result_ID`),
  KEY `fk_test_client` (`Client_ID`),
  CONSTRAINT `fk_test_client` FOREIGN KEY (`Client_ID`) REFERENCES `clients` (`Client_ID`) ON DELETE CASCADE
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_uca1400_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `test_results`
--

LOCK TABLES `test_results` WRITE;
/*!40000 ALTER TABLE `test_results` DISABLE KEYS */;
set autocommit=0;
/*!40000 ALTER TABLE `test_results` ENABLE KEYS */;
UNLOCK TABLES;
commit;

--
-- Table structure for table `therapy_plans`
--

DROP TABLE IF EXISTS `therapy_plans`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!40101 SET character_set_client = utf8mb4 */;
CREATE TABLE `therapy_plans` (
  `Plan_ID` int(11) NOT NULL AUTO_INCREMENT,
  `Client_ID` int(11) NOT NULL,
  `Counselor_ID` int(11) NOT NULL,
  `Description` text DEFAULT NULL,
  `Start_Date` date DEFAULT NULL,
  `End_Date` date DEFAULT NULL,
  PRIMARY KEY (`Plan_ID`),
  KEY `fk_plan_client` (`Client_ID`),
  KEY `fk_plan_counselor` (`Counselor_ID`),
  CONSTRAINT `fk_plan_client` FOREIGN KEY (`Client_ID`) REFERENCES `clients` (`Client_ID`) ON DELETE CASCADE,
  CONSTRAINT `fk_plan_counselor` FOREIGN KEY (`Counselor_ID`) REFERENCES `counselors` (`Counselor_ID`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_uca1400_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `therapy_plans`
--

LOCK TABLES `therapy_plans` WRITE;
/*!40000 ALTER TABLE `therapy_plans` DISABLE KEYS */;
set autocommit=0;
/*!40000 ALTER TABLE `therapy_plans` ENABLE KEYS */;
UNLOCK TABLES;
commit;

--
-- Table structure for table `users`
--

DROP TABLE IF EXISTS `users`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!40101 SET character_set_client = utf8mb4 */;
CREATE TABLE `users` (
  `User_ID` int(11) NOT NULL AUTO_INCREMENT,
  `Email` varchar(150) NOT NULL,
  `Password` varchar(255) NOT NULL,
  `Role_type` enum('Client','Counselor','Admin') NOT NULL,
  `Phone` varchar(20) DEFAULT NULL,
  `Name` varchar(100) NOT NULL,
  `Gender` varchar(20) DEFAULT NULL,
  `Access_Level` int(11) DEFAULT 1,
  `Created_At` timestamp NULL DEFAULT current_timestamp(),
  PRIMARY KEY (`User_ID`),
  UNIQUE KEY `Email` (`Email`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_uca1400_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `users`
--

LOCK TABLES `users` WRITE;
/*!40000 ALTER TABLE `users` DISABLE KEYS */;
set autocommit=0;
/*!40000 ALTER TABLE `users` ENABLE KEYS */;
UNLOCK TABLES;
commit;
/*!40103 SET TIME_ZONE=@OLD_TIME_ZONE */;

/*!40101 SET SQL_MODE=@OLD_SQL_MODE */;
/*!40014 SET FOREIGN_KEY_CHECKS=@OLD_FOREIGN_KEY_CHECKS */;
/*!40014 SET UNIQUE_CHECKS=@OLD_UNIQUE_CHECKS */;
/*!40101 SET CHARACTER_SET_CLIENT=@OLD_CHARACTER_SET_CLIENT */;
/*!40101 SET CHARACTER_SET_RESULTS=@OLD_CHARACTER_SET_RESULTS */;
/*!40101 SET COLLATION_CONNECTION=@OLD_COLLATION_CONNECTION */;
/*M!100616 SET NOTE_VERBOSITY=@OLD_NOTE_VERBOSITY */;

-- Dump completed on 2025-12-17 12:52:29
