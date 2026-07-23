-- phpMyAdmin SQL Dump
-- version 5.2.1
-- https://www.phpmyadmin.net/
--
-- Host: 127.0.0.1
-- Generation Time: Jul 12, 2026 at 08:16 PM
-- Server version: 10.4.32-MariaDB
-- PHP Version: 8.0.30

SET SQL_MODE = "NO_AUTO_VALUE_ON_ZERO";
START TRANSACTION;
SET time_zone = "+00:00";


/*!40101 SET @OLD_CHARACTER_SET_CLIENT=@@CHARACTER_SET_CLIENT */;
/*!40101 SET @OLD_CHARACTER_SET_RESULTS=@@CHARACTER_SET_RESULTS */;
/*!40101 SET @OLD_COLLATION_CONNECTION=@@COLLATION_CONNECTION */;
/*!40101 SET NAMES utf8mb4 */;

--
-- Database: `car_dealer_db`
--

-- --------------------------------------------------------

--
-- Table structure for table `auth_group`
--

CREATE TABLE `auth_group` (
  `id` int(11) NOT NULL,
  `name` varchar(150) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

-- --------------------------------------------------------

--
-- Table structure for table `auth_group_permissions`
--

CREATE TABLE `auth_group_permissions` (
  `id` bigint(20) NOT NULL,
  `group_id` int(11) NOT NULL,
  `permission_id` int(11) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

-- --------------------------------------------------------

--
-- Table structure for table `auth_permission`
--

CREATE TABLE `auth_permission` (
  `id` int(11) NOT NULL,
  `name` varchar(255) NOT NULL,
  `content_type_id` int(11) NOT NULL,
  `codename` varchar(100) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

--
-- Dumping data for table `auth_permission`
--

INSERT INTO `auth_permission` (`id`, `name`, `content_type_id`, `codename`) VALUES
(1, 'Can add log entry', 1, 'add_logentry'),
(2, 'Can change log entry', 1, 'change_logentry'),
(3, 'Can delete log entry', 1, 'delete_logentry'),
(4, 'Can view log entry', 1, 'view_logentry'),
(5, 'Can add permission', 2, 'add_permission'),
(6, 'Can change permission', 2, 'change_permission'),
(7, 'Can delete permission', 2, 'delete_permission'),
(8, 'Can view permission', 2, 'view_permission'),
(9, 'Can add group', 3, 'add_group'),
(10, 'Can change group', 3, 'change_group'),
(11, 'Can delete group', 3, 'delete_group'),
(12, 'Can view group', 3, 'view_group'),
(13, 'Can add user', 4, 'add_user'),
(14, 'Can change user', 4, 'change_user'),
(15, 'Can delete user', 4, 'delete_user'),
(16, 'Can view user', 4, 'view_user'),
(17, 'Can add content type', 5, 'add_contenttype'),
(18, 'Can change content type', 5, 'change_contenttype'),
(19, 'Can delete content type', 5, 'delete_contenttype'),
(20, 'Can view content type', 5, 'view_contenttype'),
(21, 'Can add session', 6, 'add_session'),
(22, 'Can change session', 6, 'change_session'),
(23, 'Can delete session', 6, 'delete_session'),
(24, 'Can view session', 6, 'view_session'),
(25, 'Can add Car', 7, 'add_car'),
(26, 'Can change Car', 7, 'change_car'),
(27, 'Can delete Car', 7, 'delete_car'),
(28, 'Can view Car', 7, 'view_car'),
(29, 'Can add Customer', 8, 'add_customer'),
(30, 'Can change Customer', 8, 'change_customer'),
(31, 'Can delete Customer', 8, 'delete_customer'),
(32, 'Can view Customer', 8, 'view_customer'),
(33, 'Can add Staff Member', 9, 'add_staff'),
(34, 'Can change Staff Member', 9, 'change_staff'),
(35, 'Can delete Staff Member', 9, 'delete_staff'),
(36, 'Can view Staff Member', 9, 'view_staff'),
(37, 'Can add User Profile', 10, 'add_userprofile'),
(38, 'Can change User Profile', 10, 'change_userprofile'),
(39, 'Can delete User Profile', 10, 'delete_userprofile'),
(40, 'Can view User Profile', 10, 'view_userprofile'),
(41, 'Can add Service', 11, 'add_service'),
(42, 'Can change Service', 11, 'change_service'),
(43, 'Can delete Service', 11, 'delete_service'),
(44, 'Can view Service', 11, 'view_service'),
(45, 'Can add Sale', 12, 'add_sale'),
(46, 'Can change Sale', 12, 'change_sale'),
(47, 'Can delete Sale', 12, 'delete_sale'),
(48, 'Can view Sale', 12, 'view_sale');

-- --------------------------------------------------------

--
-- Table structure for table `auth_user`
--

CREATE TABLE `auth_user` (
  `id` int(11) NOT NULL,
  `password` varchar(128) NOT NULL,
  `last_login` datetime(6) DEFAULT NULL,
  `is_superuser` tinyint(1) NOT NULL,
  `username` varchar(150) NOT NULL,
  `first_name` varchar(150) NOT NULL,
  `last_name` varchar(150) NOT NULL,
  `email` varchar(254) NOT NULL,
  `is_staff` tinyint(1) NOT NULL,
  `is_active` tinyint(1) NOT NULL,
  `date_joined` datetime(6) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

--
-- Dumping data for table `auth_user`
--

INSERT INTO `auth_user` (`id`, `password`, `last_login`, `is_superuser`, `username`, `first_name`, `last_name`, `email`, `is_staff`, `is_active`, `date_joined`) VALUES
(1, 'pbkdf2_sha256$600000$RIcq5c9njrz6n48LY72XMu$HXYdZjip6mS7aRtkI9eUw8h9EiH0YmFLpkyxKE8RXvo=', '2026-07-03 18:25:52.182422', 1, 'admin', 'System', 'Administrator', 'admin@autodealer.com', 1, 1, '2026-07-03 18:23:28.212858'),
(2, 'pbkdf2_sha256$600000$7q94wP1MwyFziyTvHkZRH0$TIroKFyo1Jrx6+lknd9YS8moRIe9P5j0tW9NcYR7tvI=', NULL, 0, 'manager', 'Sarah', 'Manager', 'manager@autodealer.com', 0, 1, '2026-07-03 18:23:28.937373'),
(3, 'pbkdf2_sha256$600000$cmjiJCs6tfo058JfUfVV4I$0NrQ04drwvik7MrbtnHudXtWWwmPbnCQM7Gi0vV62ew=', NULL, 0, 'sales', 'Tom', 'Sales', 'sales@autodealer.com', 0, 1, '2026-07-03 18:23:29.642081'),
(4, 'pbkdf2_sha256$600000$1APHCVhYOUbLG30qMyc82d$+HNv+ErMHkYrxOlwi2ytXYUdVVmmJSqwL9uWbWjEPNA=', '2026-07-03 19:13:19.353056', 1, 'Bibek', 'Bibek', 'Rai', 'bibek@gmail.com', 1, 1, '2026-07-03 18:29:22.762753');

-- --------------------------------------------------------

--
-- Table structure for table `auth_user_groups`
--

CREATE TABLE `auth_user_groups` (
  `id` bigint(20) NOT NULL,
  `user_id` int(11) NOT NULL,
  `group_id` int(11) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

-- --------------------------------------------------------

--
-- Table structure for table `auth_user_user_permissions`
--

CREATE TABLE `auth_user_user_permissions` (
  `id` bigint(20) NOT NULL,
  `user_id` int(11) NOT NULL,
  `permission_id` int(11) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

-- --------------------------------------------------------

--
-- Table structure for table `dealership_car`
--

CREATE TABLE `dealership_car` (
  `id` bigint(20) NOT NULL,
  `make` varchar(100) NOT NULL,
  `model` varchar(100) NOT NULL,
  `year` int(10) UNSIGNED NOT NULL CHECK (`year` >= 0),
  `colour` varchar(50) NOT NULL,
  `mileage` int(10) UNSIGNED NOT NULL CHECK (`mileage` >= 0),
  `fuel_type` varchar(20) NOT NULL,
  `transmission` varchar(20) NOT NULL,
  `price` decimal(12,2) NOT NULL,
  `status` varchar(20) NOT NULL,
  `purchase_date` date NOT NULL,
  `created_at` datetime(6) NOT NULL,
  `updated_at` datetime(6) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

--
-- Dumping data for table `dealership_car`
--

INSERT INTO `dealership_car` (`id`, `make`, `model`, `year`, `colour`, `mileage`, `fuel_type`, `transmission`, `price`, `status`, `purchase_date`, `created_at`, `updated_at`) VALUES
(1, 'BMW', '3 Series', 2022, 'Black', 15000, 'Petrol', 'Automatic', 28500.00, 'Available', '2026-04-04', '2026-07-03 18:23:30.385080', '2026-07-03 18:23:30.385097'),
(2, 'Audi', 'A4', 2021, 'Silver', 22000, 'Diesel', 'Automatic', 24999.00, 'Available', '2026-03-25', '2026-07-03 18:23:30.387298', '2026-07-03 18:23:30.387316'),
(3, 'Mercedes-Benz', 'C-Class', 2023, 'White', 8000, 'Petrol', 'Automatic', 35999.00, 'Available', '2026-03-15', '2026-07-03 18:23:30.388803', '2026-07-03 18:23:30.388822'),
(4, 'Ford', 'Focus', 2020, 'Blue', 35000, 'Petrol', 'Manual', 12999.00, 'Available', '2026-03-05', '2026-07-03 18:23:30.390321', '2026-07-03 18:23:30.390340'),
(5, 'Volkswagen', 'Golf', 2022, 'Grey', 18000, 'Petrol', 'Manual', 19999.00, 'Available', '2026-02-23', '2026-07-03 18:23:30.391836', '2026-07-03 18:23:30.391855'),
(6, 'Toyota', 'Corolla', 2023, 'Red', 5000, 'Hybrid', 'Automatic', 22999.00, 'Available', '2026-02-13', '2026-07-03 18:23:30.393295', '2026-07-03 18:23:30.393313'),
(7, 'Honda', 'Civic', 2021, 'White', 28000, 'Petrol', 'Manual', 17500.00, 'Available', '2026-02-03', '2026-07-03 18:23:30.394794', '2026-07-03 18:23:30.394811'),
(8, 'Nissan', 'Qashqai', 2022, 'Black', 12000, 'Diesel', 'Manual', 21500.00, 'Available', '2026-01-24', '2026-07-03 18:23:30.396798', '2026-07-03 18:23:30.396822'),
(9, 'Tesla', 'Model 3', 2023, 'Blue', 10000, 'Electric', 'Automatic', 42000.00, 'Available', '2026-01-14', '2026-07-03 18:23:30.399536', '2026-07-03 18:23:30.399559'),
(10, 'Range Rover', 'Evoque', 2021, 'Green', 25000, 'Diesel', 'Automatic', 38500.00, 'Sold', '2026-01-04', '2026-07-03 18:23:30.402534', '2026-07-03 18:23:30.402553'),
(11, 'BMW', 'X5', 2020, 'Black', 40000, 'Diesel', 'Automatic', 32000.00, 'Sold', '2025-12-25', '2026-07-03 18:23:30.403998', '2026-07-03 18:23:30.404015'),
(12, 'Audi', 'Q5', 2022, 'Grey', 15000, 'Petrol', 'Automatic', 34500.00, 'Sold', '2025-12-15', '2026-07-03 18:23:30.405596', '2026-07-03 18:23:30.405616');

-- --------------------------------------------------------

--
-- Table structure for table `dealership_customer`
--

CREATE TABLE `dealership_customer` (
  `id` bigint(20) NOT NULL,
  `first_name` varchar(100) NOT NULL,
  `last_name` varchar(100) NOT NULL,
  `address` varchar(255) NOT NULL,
  `city` varchar(100) NOT NULL,
  `postcode` varchar(20) NOT NULL,
  `phone` varchar(20) NOT NULL,
  `email` varchar(254) NOT NULL,
  `created_at` datetime(6) NOT NULL,
  `updated_at` datetime(6) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

--
-- Dumping data for table `dealership_customer`
--

INSERT INTO `dealership_customer` (`id`, `first_name`, `last_name`, `address`, `city`, `postcode`, `phone`, `email`, `created_at`, `updated_at`) VALUES
(1, 'John', 'Smith', '42 High Street', 'London', 'SW1A 1AA', '07700900201', 'john.smith@email.com', '2026-07-03 18:23:30.372797', '2026-07-03 18:23:30.372822'),
(2, 'Jane', 'Doe', '15 Oak Avenue', 'Manchester', 'M1 2AB', '07700900202', 'jane.doe@email.com', '2026-07-03 18:23:30.374981', '2026-07-03 18:23:30.375009'),
(3, 'Robert', 'Johnson', '8 Park Road', 'Birmingham', 'B1 3CD', '07700900203', 'robert.j@email.com', '2026-07-03 18:23:30.376467', '2026-07-03 18:23:30.376493'),
(4, 'Alice', 'Williams', '23 Church Lane', 'Leeds', 'LS1 4EF', '07700900204', 'alice.w@email.com', '2026-07-03 18:23:30.377976', '2026-07-03 18:23:30.378002'),
(5, 'Chris', 'Davies', '56 Station Road', 'Bristol', 'BS1 5GH', '07700900205', 'chris.d@email.com', '2026-07-03 18:23:30.379430', '2026-07-03 18:31:32.093746'),
(6, 'Emma', 'Thomas', '91 Mill Street', 'Liverpool', 'L1 6IJ', '07700900206', 'emma.t@email.com', '2026-07-03 18:23:30.381863', '2026-07-03 18:23:30.381889');

-- --------------------------------------------------------

--
-- Table structure for table `dealership_sale`
--

CREATE TABLE `dealership_sale` (
  `id` bigint(20) NOT NULL,
  `sale_date` date NOT NULL,
  `sale_price` decimal(12,2) NOT NULL,
  `payment_method` varchar(20) NOT NULL,
  `created_at` datetime(6) NOT NULL,
  `updated_at` datetime(6) NOT NULL,
  `car_id` bigint(20) NOT NULL,
  `customer_id` bigint(20) NOT NULL,
  `staff_id` bigint(20) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

--
-- Dumping data for table `dealership_sale`
--

INSERT INTO `dealership_sale` (`id`, `sale_date`, `sale_price`, `payment_method`, `created_at`, `updated_at`, `car_id`, `customer_id`, `staff_id`) VALUES
(1, '2026-06-03', 38500.00, 'Finance', '2026-07-03 18:23:30.407198', '2026-07-03 18:23:30.407216', 10, 1, 1),
(2, '2026-05-19', 32000.00, 'Cash', '2026-07-03 18:23:30.409943', '2026-07-03 18:23:30.409964', 11, 2, 2),
(3, '2026-05-04', 34500.00, 'Bank Transfer', '2026-07-03 18:23:30.411720', '2026-07-03 18:23:30.411740', 12, 3, 3);

-- --------------------------------------------------------

--
-- Table structure for table `dealership_service`
--

CREATE TABLE `dealership_service` (
  `id` bigint(20) NOT NULL,
  `service_date` date NOT NULL,
  `service_type` varchar(50) NOT NULL,
  `service_cost` decimal(10,2) NOT NULL,
  `notes` longtext NOT NULL,
  `created_at` datetime(6) NOT NULL,
  `updated_at` datetime(6) NOT NULL,
  `car_id` bigint(20) NOT NULL,
  `staff_id` bigint(20) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

--
-- Dumping data for table `dealership_service`
--

INSERT INTO `dealership_service` (`id`, `service_date`, `service_type`, `service_cost`, `notes`, `created_at`, `updated_at`, `car_id`, `staff_id`) VALUES
(1, '2026-06-13', 'MOT', 50.00, 'Routine mot completed.', '2026-07-03 18:23:30.415066', '2026-07-03 18:23:30.415085', 1, 4),
(2, '2026-06-08', 'Service', 75.00, 'Routine service completed.', '2026-07-03 18:23:30.419573', '2026-07-03 18:23:30.419593', 2, 4),
(3, '2026-06-03', 'Oil Change', 100.00, 'Routine oil change completed.', '2026-07-03 18:23:30.421274', '2026-07-03 18:23:30.421293', 3, 4),
(4, '2026-05-29', 'Tyres', 125.00, 'Routine tyres completed.', '2026-07-03 18:23:30.422800', '2026-07-03 18:23:30.422818', 4, 4),
(5, '2026-05-24', 'Brakes', 150.00, 'Routine brakes completed.', '2026-07-03 18:23:30.424267', '2026-07-03 18:23:30.424286', 5, 4),
(6, '2026-05-19', 'Inspection', 175.00, 'Routine inspection completed.', '2026-07-03 18:23:30.425811', '2026-07-03 18:23:30.425831', 6, 4),
(7, '2026-05-14', 'MOT', 200.00, 'Routine mot completed.', '2026-07-03 18:23:30.427315', '2026-07-03 18:23:30.427336', 7, 4),
(8, '2026-05-09', 'Service', 225.00, 'Routine service completed.', '2026-07-03 18:23:30.428744', '2026-07-03 18:23:30.428766', 8, 4),
(9, '2026-07-10', 'Service', 199.00, 'Scheduled annual service.', '2026-07-03 18:23:30.431463', '2026-07-03 18:23:30.431484', 3, 4),
(10, '2026-07-20', 'Service', 199.00, 'Scheduled annual service.', '2026-07-03 18:23:30.435110', '2026-07-03 18:23:30.435131', 4, 4),
(11, '2026-07-30', 'Service', 199.00, 'Scheduled annual service.', '2026-07-03 18:23:30.436778', '2026-07-03 18:23:30.436796', 5, 4);

-- --------------------------------------------------------

--
-- Table structure for table `dealership_staff`
--

CREATE TABLE `dealership_staff` (
  `id` bigint(20) NOT NULL,
  `first_name` varchar(100) NOT NULL,
  `last_name` varchar(100) NOT NULL,
  `job_title` varchar(100) NOT NULL,
  `phone` varchar(20) NOT NULL,
  `email` varchar(254) NOT NULL,
  `created_at` datetime(6) NOT NULL,
  `updated_at` datetime(6) NOT NULL,
  `user_id` int(11) DEFAULT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

--
-- Dumping data for table `dealership_staff`
--

INSERT INTO `dealership_staff` (`id`, `first_name`, `last_name`, `job_title`, `phone`, `email`, `created_at`, `updated_at`, `user_id`) VALUES
(1, 'James', 'Wilson', 'Sales Manager', '07700900101', 'james.wilson@autodealer.com', '2026-07-03 18:23:30.360582', '2026-07-03 18:23:30.360610', NULL),
(2, 'Emily', 'Clark', 'Sales Executive', '07700900102', 'emily.clark@autodealer.com', '2026-07-03 18:23:30.363801', '2026-07-03 18:23:30.363834', NULL),
(3, 'Michael', 'Brown', 'Sales Executive', '07700900103', 'michael.brown@autodealer.com', '2026-07-03 18:23:30.365849', '2026-07-03 18:23:30.365876', NULL),
(4, 'Lisa', 'Taylor', 'Service Advisor', '07700900104', 'lisa.taylor@autodealer.com', '2026-07-03 18:23:30.369561', '2026-07-03 18:23:30.369586', NULL),
(5, 'David', 'Anderson', 'Finance Manager', '07700900105', 'david.anderson@autodealer.com', '2026-07-03 18:23:30.371108', '2026-07-03 18:23:30.371139', NULL);

-- --------------------------------------------------------

--
-- Table structure for table `dealership_userprofile`
--

CREATE TABLE `dealership_userprofile` (
  `id` bigint(20) NOT NULL,
  `role` varchar(20) NOT NULL,
  `phone` varchar(20) NOT NULL,
  `user_id` int(11) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

--
-- Dumping data for table `dealership_userprofile`
--

INSERT INTO `dealership_userprofile` (`id`, `role`, `phone`, `user_id`) VALUES
(1, 'admin', '', 1),
(2, 'manager', '', 2),
(3, 'salesperson', '', 3),
(4, 'admin', '', 4);

-- --------------------------------------------------------

--
-- Table structure for table `django_admin_log`
--

CREATE TABLE `django_admin_log` (
  `id` int(11) NOT NULL,
  `action_time` datetime(6) NOT NULL,
  `object_id` longtext DEFAULT NULL,
  `object_repr` varchar(200) NOT NULL,
  `action_flag` smallint(5) UNSIGNED NOT NULL CHECK (`action_flag` >= 0),
  `change_message` longtext NOT NULL,
  `content_type_id` int(11) DEFAULT NULL,
  `user_id` int(11) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

-- --------------------------------------------------------

--
-- Table structure for table `django_content_type`
--

CREATE TABLE `django_content_type` (
  `id` int(11) NOT NULL,
  `app_label` varchar(100) NOT NULL,
  `model` varchar(100) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

--
-- Dumping data for table `django_content_type`
--

INSERT INTO `django_content_type` (`id`, `app_label`, `model`) VALUES
(1, 'admin', 'logentry'),
(3, 'auth', 'group'),
(2, 'auth', 'permission'),
(4, 'auth', 'user'),
(5, 'contenttypes', 'contenttype'),
(7, 'dealership', 'car'),
(8, 'dealership', 'customer'),
(12, 'dealership', 'sale'),
(11, 'dealership', 'service'),
(9, 'dealership', 'staff'),
(10, 'dealership', 'userprofile'),
(6, 'sessions', 'session');

-- --------------------------------------------------------

--
-- Table structure for table `django_migrations`
--

CREATE TABLE `django_migrations` (
  `id` bigint(20) NOT NULL,
  `app` varchar(255) NOT NULL,
  `name` varchar(255) NOT NULL,
  `applied` datetime(6) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

--
-- Dumping data for table `django_migrations`
--

INSERT INTO `django_migrations` (`id`, `app`, `name`, `applied`) VALUES
(1, 'contenttypes', '0001_initial', '2026-07-03 18:23:25.282669'),
(2, 'auth', '0001_initial', '2026-07-03 18:23:25.874319'),
(3, 'admin', '0001_initial', '2026-07-03 18:23:26.012915'),
(4, 'admin', '0002_logentry_remove_auto_add', '2026-07-03 18:23:26.024204'),
(5, 'admin', '0003_logentry_add_action_flag_choices', '2026-07-03 18:23:26.031721'),
(6, 'contenttypes', '0002_remove_content_type_name', '2026-07-03 18:23:26.125459'),
(7, 'auth', '0002_alter_permission_name_max_length', '2026-07-03 18:23:26.186346'),
(8, 'auth', '0003_alter_user_email_max_length', '2026-07-03 18:23:26.201920'),
(9, 'auth', '0004_alter_user_username_opts', '2026-07-03 18:23:26.211146'),
(10, 'auth', '0005_alter_user_last_login_null', '2026-07-03 18:23:26.279993'),
(11, 'auth', '0006_require_contenttypes_0002', '2026-07-03 18:23:26.282778'),
(12, 'auth', '0007_alter_validators_add_error_messages', '2026-07-03 18:23:26.293900'),
(13, 'auth', '0008_alter_user_username_max_length', '2026-07-03 18:23:26.314150'),
(14, 'auth', '0009_alter_user_last_name_max_length', '2026-07-03 18:23:26.332216'),
(15, 'auth', '0010_alter_group_name_max_length', '2026-07-03 18:23:26.360046'),
(16, 'auth', '0011_update_proxy_permissions', '2026-07-03 18:23:26.380244'),
(17, 'auth', '0012_alter_user_first_name_max_length', '2026-07-03 18:23:26.394315'),
(18, 'dealership', '0001_initial', '2026-07-03 18:23:26.969864'),
(19, 'sessions', '0001_initial', '2026-07-03 18:23:27.004634');

-- --------------------------------------------------------

--
-- Table structure for table `django_session`
--

CREATE TABLE `django_session` (
  `session_key` varchar(40) NOT NULL,
  `session_data` longtext NOT NULL,
  `expire_date` datetime(6) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

--
-- Dumping data for table `django_session`
--

INSERT INTO `django_session` (`session_key`, `session_data`, `expire_date`) VALUES
('q9pvroulr5mlisa5vnveydd8eq5o7evz', '.eJxVjMsOwiAQAP9lz4YAhS306N1vILs8pGpoUtqT8d9Nkx70OjOZNwTatxr2ntcwJ5jAwOWXMcVnbodID2r3RcSlbevM4kjEabu4LSm_rmf7N6jUK0wQDTljSCbjaTQl86DQIvtCtujio0KnNQ7KR45krXSYyWlJyIkzjg4-X-lLOAk:1wfjKB:mw79ZLJEd8tebwrzPGsGWEJZDg2zH-wOs6ssAHR993U', '2026-07-17 19:13:19.360003');

--
-- Indexes for dumped tables
--

--
-- Indexes for table `auth_group`
--
ALTER TABLE `auth_group`
  ADD PRIMARY KEY (`id`),
  ADD UNIQUE KEY `name` (`name`);

--
-- Indexes for table `auth_group_permissions`
--
ALTER TABLE `auth_group_permissions`
  ADD PRIMARY KEY (`id`),
  ADD UNIQUE KEY `auth_group_permissions_group_id_permission_id_0cd325b0_uniq` (`group_id`,`permission_id`),
  ADD KEY `auth_group_permissio_permission_id_84c5c92e_fk_auth_perm` (`permission_id`);

--
-- Indexes for table `auth_permission`
--
ALTER TABLE `auth_permission`
  ADD PRIMARY KEY (`id`),
  ADD UNIQUE KEY `auth_permission_content_type_id_codename_01ab375a_uniq` (`content_type_id`,`codename`);

--
-- Indexes for table `auth_user`
--
ALTER TABLE `auth_user`
  ADD PRIMARY KEY (`id`),
  ADD UNIQUE KEY `username` (`username`);

--
-- Indexes for table `auth_user_groups`
--
ALTER TABLE `auth_user_groups`
  ADD PRIMARY KEY (`id`),
  ADD UNIQUE KEY `auth_user_groups_user_id_group_id_94350c0c_uniq` (`user_id`,`group_id`),
  ADD KEY `auth_user_groups_group_id_97559544_fk_auth_group_id` (`group_id`);

--
-- Indexes for table `auth_user_user_permissions`
--
ALTER TABLE `auth_user_user_permissions`
  ADD PRIMARY KEY (`id`),
  ADD UNIQUE KEY `auth_user_user_permissions_user_id_permission_id_14a6b632_uniq` (`user_id`,`permission_id`),
  ADD KEY `auth_user_user_permi_permission_id_1fbb5f2c_fk_auth_perm` (`permission_id`);

--
-- Indexes for table `dealership_car`
--
ALTER TABLE `dealership_car`
  ADD PRIMARY KEY (`id`);

--
-- Indexes for table `dealership_customer`
--
ALTER TABLE `dealership_customer`
  ADD PRIMARY KEY (`id`);

--
-- Indexes for table `dealership_sale`
--
ALTER TABLE `dealership_sale`
  ADD PRIMARY KEY (`id`),
  ADD KEY `dealership_sale_car_id_c6d3b0e3_fk_dealership_car_id` (`car_id`),
  ADD KEY `dealership_sale_customer_id_d260948b_fk_dealership_customer_id` (`customer_id`),
  ADD KEY `dealership_sale_staff_id_75872da2_fk_dealership_staff_id` (`staff_id`);

--
-- Indexes for table `dealership_service`
--
ALTER TABLE `dealership_service`
  ADD PRIMARY KEY (`id`),
  ADD KEY `dealership_service_car_id_0e3cac3e_fk_dealership_car_id` (`car_id`),
  ADD KEY `dealership_service_staff_id_23264d79_fk_dealership_staff_id` (`staff_id`);

--
-- Indexes for table `dealership_staff`
--
ALTER TABLE `dealership_staff`
  ADD PRIMARY KEY (`id`),
  ADD UNIQUE KEY `user_id` (`user_id`);

--
-- Indexes for table `dealership_userprofile`
--
ALTER TABLE `dealership_userprofile`
  ADD PRIMARY KEY (`id`),
  ADD UNIQUE KEY `user_id` (`user_id`);

--
-- Indexes for table `django_admin_log`
--
ALTER TABLE `django_admin_log`
  ADD PRIMARY KEY (`id`),
  ADD KEY `django_admin_log_content_type_id_c4bce8eb_fk_django_co` (`content_type_id`),
  ADD KEY `django_admin_log_user_id_c564eba6_fk_auth_user_id` (`user_id`);

--
-- Indexes for table `django_content_type`
--
ALTER TABLE `django_content_type`
  ADD PRIMARY KEY (`id`),
  ADD UNIQUE KEY `django_content_type_app_label_model_76bd3d3b_uniq` (`app_label`,`model`);

--
-- Indexes for table `django_migrations`
--
ALTER TABLE `django_migrations`
  ADD PRIMARY KEY (`id`);

--
-- Indexes for table `django_session`
--
ALTER TABLE `django_session`
  ADD PRIMARY KEY (`session_key`),
  ADD KEY `django_session_expire_date_a5c62663` (`expire_date`);

--
-- AUTO_INCREMENT for dumped tables
--

--
-- AUTO_INCREMENT for table `auth_group`
--
ALTER TABLE `auth_group`
  MODIFY `id` int(11) NOT NULL AUTO_INCREMENT;

--
-- AUTO_INCREMENT for table `auth_group_permissions`
--
ALTER TABLE `auth_group_permissions`
  MODIFY `id` bigint(20) NOT NULL AUTO_INCREMENT;

--
-- AUTO_INCREMENT for table `auth_permission`
--
ALTER TABLE `auth_permission`
  MODIFY `id` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=49;

--
-- AUTO_INCREMENT for table `auth_user`
--
ALTER TABLE `auth_user`
  MODIFY `id` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=5;

--
-- AUTO_INCREMENT for table `auth_user_groups`
--
ALTER TABLE `auth_user_groups`
  MODIFY `id` bigint(20) NOT NULL AUTO_INCREMENT;

--
-- AUTO_INCREMENT for table `auth_user_user_permissions`
--
ALTER TABLE `auth_user_user_permissions`
  MODIFY `id` bigint(20) NOT NULL AUTO_INCREMENT;

--
-- AUTO_INCREMENT for table `dealership_car`
--
ALTER TABLE `dealership_car`
  MODIFY `id` bigint(20) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=13;

--
-- AUTO_INCREMENT for table `dealership_customer`
--
ALTER TABLE `dealership_customer`
  MODIFY `id` bigint(20) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=7;

--
-- AUTO_INCREMENT for table `dealership_sale`
--
ALTER TABLE `dealership_sale`
  MODIFY `id` bigint(20) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=4;

--
-- AUTO_INCREMENT for table `dealership_service`
--
ALTER TABLE `dealership_service`
  MODIFY `id` bigint(20) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=12;

--
-- AUTO_INCREMENT for table `dealership_staff`
--
ALTER TABLE `dealership_staff`
  MODIFY `id` bigint(20) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=6;

--
-- AUTO_INCREMENT for table `dealership_userprofile`
--
ALTER TABLE `dealership_userprofile`
  MODIFY `id` bigint(20) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=5;

--
-- AUTO_INCREMENT for table `django_admin_log`
--
ALTER TABLE `django_admin_log`
  MODIFY `id` int(11) NOT NULL AUTO_INCREMENT;

--
-- AUTO_INCREMENT for table `django_content_type`
--
ALTER TABLE `django_content_type`
  MODIFY `id` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=13;

--
-- AUTO_INCREMENT for table `django_migrations`
--
ALTER TABLE `django_migrations`
  MODIFY `id` bigint(20) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=20;

--
-- Constraints for dumped tables
--

--
-- Constraints for table `auth_group_permissions`
--
ALTER TABLE `auth_group_permissions`
  ADD CONSTRAINT `auth_group_permissio_permission_id_84c5c92e_fk_auth_perm` FOREIGN KEY (`permission_id`) REFERENCES `auth_permission` (`id`),
  ADD CONSTRAINT `auth_group_permissions_group_id_b120cbf9_fk_auth_group_id` FOREIGN KEY (`group_id`) REFERENCES `auth_group` (`id`);

--
-- Constraints for table `auth_permission`
--
ALTER TABLE `auth_permission`
  ADD CONSTRAINT `auth_permission_content_type_id_2f476e4b_fk_django_co` FOREIGN KEY (`content_type_id`) REFERENCES `django_content_type` (`id`);

--
-- Constraints for table `auth_user_groups`
--
ALTER TABLE `auth_user_groups`
  ADD CONSTRAINT `auth_user_groups_group_id_97559544_fk_auth_group_id` FOREIGN KEY (`group_id`) REFERENCES `auth_group` (`id`),
  ADD CONSTRAINT `auth_user_groups_user_id_6a12ed8b_fk_auth_user_id` FOREIGN KEY (`user_id`) REFERENCES `auth_user` (`id`);

--
-- Constraints for table `auth_user_user_permissions`
--
ALTER TABLE `auth_user_user_permissions`
  ADD CONSTRAINT `auth_user_user_permi_permission_id_1fbb5f2c_fk_auth_perm` FOREIGN KEY (`permission_id`) REFERENCES `auth_permission` (`id`),
  ADD CONSTRAINT `auth_user_user_permissions_user_id_a95ead1b_fk_auth_user_id` FOREIGN KEY (`user_id`) REFERENCES `auth_user` (`id`);

--
-- Constraints for table `dealership_sale`
--
ALTER TABLE `dealership_sale`
  ADD CONSTRAINT `dealership_sale_car_id_c6d3b0e3_fk_dealership_car_id` FOREIGN KEY (`car_id`) REFERENCES `dealership_car` (`id`),
  ADD CONSTRAINT `dealership_sale_customer_id_d260948b_fk_dealership_customer_id` FOREIGN KEY (`customer_id`) REFERENCES `dealership_customer` (`id`),
  ADD CONSTRAINT `dealership_sale_staff_id_75872da2_fk_dealership_staff_id` FOREIGN KEY (`staff_id`) REFERENCES `dealership_staff` (`id`);

--
-- Constraints for table `dealership_service`
--
ALTER TABLE `dealership_service`
  ADD CONSTRAINT `dealership_service_car_id_0e3cac3e_fk_dealership_car_id` FOREIGN KEY (`car_id`) REFERENCES `dealership_car` (`id`),
  ADD CONSTRAINT `dealership_service_staff_id_23264d79_fk_dealership_staff_id` FOREIGN KEY (`staff_id`) REFERENCES `dealership_staff` (`id`);

--
-- Constraints for table `dealership_staff`
--
ALTER TABLE `dealership_staff`
  ADD CONSTRAINT `dealership_staff_user_id_02a00b85_fk_auth_user_id` FOREIGN KEY (`user_id`) REFERENCES `auth_user` (`id`);

--
-- Constraints for table `dealership_userprofile`
--
ALTER TABLE `dealership_userprofile`
  ADD CONSTRAINT `dealership_userprofile_user_id_28ea959b_fk_auth_user_id` FOREIGN KEY (`user_id`) REFERENCES `auth_user` (`id`);

--
-- Constraints for table `django_admin_log`
--
ALTER TABLE `django_admin_log`
  ADD CONSTRAINT `django_admin_log_content_type_id_c4bce8eb_fk_django_co` FOREIGN KEY (`content_type_id`) REFERENCES `django_content_type` (`id`),
  ADD CONSTRAINT `django_admin_log_user_id_c564eba6_fk_auth_user_id` FOREIGN KEY (`user_id`) REFERENCES `auth_user` (`id`);
COMMIT;

/*!40101 SET CHARACTER_SET_CLIENT=@OLD_CHARACTER_SET_CLIENT */;
/*!40101 SET CHARACTER_SET_RESULTS=@OLD_CHARACTER_SET_RESULTS */;
/*!40101 SET COLLATION_CONNECTION=@OLD_COLLATION_CONNECTION */;
