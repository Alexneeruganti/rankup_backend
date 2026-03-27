-- phpMyAdmin SQL Dump
-- version 5.2.1
-- https://www.phpmyadmin.net/
--
-- Host: 127.0.0.1
-- Generation Time: Mar 24, 2026 at 08:32 AM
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
-- Database: `rankup`
--

-- --------------------------------------------------------

--
-- Table structure for table `announcements`
--

CREATE TABLE `announcements` (
  `id` varchar(255) NOT NULL,
  `title` varchar(500) NOT NULL,
  `message` text NOT NULL,
  `audience` varchar(100) NOT NULL,
  `timestamp` bigint(20) NOT NULL,
  `date_string` varchar(100) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data for table `announcements`
--

INSERT INTO `announcements` (`id`, `title`, `message`, `audience`, `timestamp`, `date_string`) VALUES
('0324a386-5dc7-437f-b481-d25df9ca1574', 'Testimony by NEERUGANTI ALEX', 'I am overwhelmed', 'All Users', 1772435390218, '02 Mar 2026, 12:39 PM'),
('1772435429083', 'Simmam', 'Get ready', 'Students Only', 1772435429083, '02 Mar, 12:40 PM');

-- --------------------------------------------------------

--
-- Table structure for table `app_settings`
--

CREATE TABLE `app_settings` (
  `id` int(11) NOT NULL DEFAULT 1,
  `aptitude_tests` tinyint(1) DEFAULT 1,
  `coding_practice` tinyint(1) DEFAULT 1,
  `leaderboard` tinyint(1) DEFAULT 1,
  `learning_resources` tinyint(1) DEFAULT 1,
  `push_notifications` tinyint(1) DEFAULT 1,
  `email_notifications` tinyint(1) DEFAULT 1,
  `maintenance_mode` tinyint(1) DEFAULT 0,
  `new_registrations` tinyint(1) DEFAULT 1
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data for table `app_settings`
--

INSERT INTO `app_settings` (`id`, `aptitude_tests`, `coding_practice`, `leaderboard`, `learning_resources`, `push_notifications`, `email_notifications`, `maintenance_mode`, `new_registrations`) VALUES
(1, 1, 1, 1, 1, 0, 0, 0, 1);

-- --------------------------------------------------------

--
-- Table structure for table `class_students`
--

CREATE TABLE `class_students` (
  `id` int(11) NOT NULL,
  `faculty_id` int(11) NOT NULL,
  `student_id` int(11) NOT NULL,
  `joined_at` timestamp NOT NULL DEFAULT current_timestamp()
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

-- --------------------------------------------------------

--
-- Table structure for table `coding_challenges`
--

CREATE TABLE `coding_challenges` (
  `id` int(11) NOT NULL,
  `test_id` int(11) DEFAULT NULL,
  `title` varchar(255) NOT NULL,
  `description` text NOT NULL,
  `difficulty` varchar(20) DEFAULT NULL,
  `constraints` text DEFAULT NULL,
  `input_format` text DEFAULT NULL,
  `output_format` text DEFAULT NULL,
  `sample_input` text DEFAULT NULL,
  `sample_output` text DEFAULT NULL,
  `hidden_test_cases` longtext CHARACTER SET utf8mb4 COLLATE utf8mb4_bin DEFAULT NULL CHECK (json_valid(`hidden_test_cases`))
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

-- --------------------------------------------------------

--
-- Table structure for table `communication_exercises`
--

CREATE TABLE `communication_exercises` (
  `id` int(11) NOT NULL,
  `type` varchar(50) NOT NULL,
  `paragraph` text DEFAULT NULL,
  `question` text NOT NULL,
  `option_a` varchar(255) DEFAULT NULL,
  `option_b` varchar(255) DEFAULT NULL,
  `option_c` varchar(255) DEFAULT NULL,
  `option_d` varchar(255) DEFAULT NULL,
  `answer` varchar(255) NOT NULL,
  `created_at` timestamp NOT NULL DEFAULT current_timestamp()
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data for table `communication_exercises`
--

INSERT INTO `communication_exercises` (`id`, `type`, `paragraph`, `question`, `option_a`, `option_b`, `option_c`, `option_d`, `answer`, `created_at`) VALUES
(1, 'para_ques', 'The rise of AI has transformed various industries.', 'What has the rise of AI transformed?', 'Only healthcare', 'Various industries', 'Only schools', 'None', 'B', '2026-03-02 07:32:53'),
(2, 'blanks', NULL, 'She _______ her work on time.', 'finish', 'finishes', 'finishing', 'finished', 'finishes', '2026-03-02 07:32:53'),
(3, 'speech_to_text', 'Read clearly.', 'I love technology\r\n', NULL, NULL, NULL, NULL, 'I love technology', '2026-03-02 07:32:53'),
(4, 'para_ques', 'Digital transformation is changing the way businesses operate. It involves integrating technology into all areas of a business, fundamentally changing how you deliver value to customers.', 'What does digital transformation involve?', 'Technology integration', 'Cutting costs', 'Hiring more staff', 'Changing office hours', 'A', '2026-03-02 07:52:37'),
(5, 'para_ques', 'The ecosystem is a community of living organisms in conjunction with the nonliving components of their environment, interacting as a system.', 'What defines an ecosystem?', 'Only plants', 'Living and nonliving interactions', 'Only water bodies', 'Desert regions', 'B', '2026-03-02 07:52:37'),
(6, 'para_ques', 'Robotics is an interdisciplinary branch of computer science and engineering. Robots are used in manufacturing, medicine, and space exploration.', 'What is robotics a branch of?', 'Finance', 'Computer science and engineering', 'Geology', 'Art', 'B', '2026-03-02 07:52:37'),
(7, 'para_ques', 'Renewable energy comes from natural sources that are constantly replenished. Examples include solar, wind, and hydroelectric power.', 'Which of these is a renewable energy source?', 'Coal', 'Natural Gas', 'Solar', 'Oil', 'C', '2026-03-02 07:52:37'),
(8, 'para_ques', 'Mindfulness is the psychological process of purposely bringing one\'s attention to experiences occurring in the present moment.', 'What is mindfulness?', 'Planning the future', 'Present moment attention', 'Sleeping', 'Daydreaming', 'B', '2026-03-02 07:52:37'),
(9, 'para_ques', 'Cybersecurity is the practice of protecting systems, networks, and programs from digital attacks.', 'What is the goal of cybersecurity?', 'Attacking others', 'Protecting digital systems', 'Building websites', 'Selling computers', 'B', '2026-03-02 07:52:37'),
(10, 'para_ques', 'The Great Wall of China is a series of fortifications that were built across the historical northern borders of ancient Chinese states.', 'What was the Great Wall built for?', 'Trade', 'Fortifications', 'Agriculture', 'Tourism', 'B', '2026-03-02 07:52:37'),
(11, 'para_ques', 'Photosynthesis is a process used by plants and other organisms to convert light energy into chemical energy.', 'What do plants convert in photosynthesis?', 'Soil to water', 'Light energy to chemical energy', 'Wind to power', 'Heat to cold', 'B', '2026-03-02 07:52:37'),
(12, 'para_ques', 'SpaceX is an American aerospace manufacturer and space transportation services company founded by Elon Musk.', 'Who founded SpaceX?', 'Jeff Bezos', 'Elon Musk', 'Bill Gates', 'Tim Cook', 'B', '2026-03-02 07:52:37'),
(13, 'para_ques', 'Artificial Intelligence refers to the simulation of human intelligence in machines that are programmed to think like humans.', 'What does AI simulate?', 'Animal instincts', 'Human intelligence', 'Weather patterns', 'Alien life', 'B', '2026-03-02 07:52:37'),
(14, 'blanks', NULL, 'He _______ to the gym every morning.', 'go', 'goes', 'going', 'gone', 'goes', '2026-03-02 07:52:37'),
(15, 'blanks', NULL, 'They _______ playing football when it started to rain.', 'was', 'were', 'is', 'am', 'were', '2026-03-02 07:52:37'),
(16, 'blanks', NULL, 'I have _______ my keys in the car.', 'leave', 'left', 'leaves', 'leaving', 'left', '2026-03-02 07:52:37'),
(17, 'blanks', NULL, 'She is the _______ girl in the class.', 'smart', 'smarter', 'smartest', 'smartly', 'smartest', '2026-03-02 07:52:37'),
(18, 'blanks', NULL, 'We _______ stay at home if it rains.', 'will', 'would', 'shall', 'should', 'will', '2026-03-02 07:52:37'),
(19, 'blanks', NULL, 'The cat _______ under the table.', 'is sitting', 'sit', 'sits', 'sitting', 'is sitting', '2026-03-02 07:52:37'),
(20, 'blanks', NULL, 'You _______ visit the doctor if you feel sick.', 'must', 'can', 'should', 'might', 'should', '2026-03-02 07:52:37'),
(21, 'blanks', NULL, 'Neither of the boys _______ present.', 'was', 'were', 'are', 'am', 'was', '2026-03-02 07:52:37'),
(22, 'blanks', NULL, 'The sun _______ in the east.', 'rise', 'rises', 'rising', 'rose', 'rises', '2026-03-02 07:52:37'),
(23, 'blanks', NULL, 'If I _______ a bird, I would fly.', 'was', 'were', 'am', 'be', 'were', '2026-03-02 07:52:37'),
(24, 'blanks', NULL, 'He has been working here _______ 2010.', 'for', 'since', 'from', 'at', 'since', '2026-03-02 07:52:37'),
(25, 'blanks', NULL, 'Look at _______ clouds!', 'this', 'that', 'these', 'those', 'those', '2026-03-02 07:52:37'),
(26, 'blanks', NULL, 'Which is the _______ mountain in the world?', 'high', 'higher', 'highest', 'highly', 'highest', '2026-03-02 07:52:37'),
(27, 'blanks', NULL, 'I don\'t like _______ coffee.', 'much', 'many', 'some', 'any', 'any', '2026-03-02 07:52:37'),
(28, 'blanks', NULL, 'She _______ speak three languages fluently.', 'can', 'must', 'might', 'shall', 'can', '2026-03-02 07:52:37'),
(29, 'speech_to_text', 'Read clearly.', 'Speak the sentence shown below.', NULL, NULL, NULL, NULL, 'Good morning, how are you today?', '2026-03-02 07:52:37'),
(30, 'speech_to_text', 'Read clearly.', 'Speak the sentence shown below.', NULL, NULL, NULL, NULL, 'Artificial intelligence is shaping our future.', '2026-03-02 07:52:37'),
(31, 'speech_to_text', 'Read clearly.', 'Speak the sentence shown below.', NULL, NULL, NULL, NULL, 'I enjoy learning new programming languages.', '2026-03-02 07:52:37'),
(32, 'speech_to_text', 'Read clearly.', 'Speak the sentence shown below.', NULL, NULL, NULL, NULL, 'The weather is very pleasant this evening.', '2026-03-02 07:52:37'),
(33, 'speech_to_text', 'Read clearly.', 'Speak the sentence shown below.', NULL, NULL, NULL, NULL, 'Consistency is the key to success.', '2026-03-02 07:52:37'),
(34, 'speech_to_text', 'Read clearly.', 'Speak the sentence shown below.', NULL, NULL, NULL, NULL, 'Please read the instructions carefully.', '2026-03-02 07:52:37'),
(35, 'speech_to_text', 'Read clearly.', 'Speak the sentence shown below.', NULL, NULL, NULL, NULL, 'Effective communication is a vital skill.', '2026-03-02 07:52:37'),
(36, 'speech_to_text', 'Read clearly.', 'Speak the sentence shown below.', NULL, NULL, NULL, NULL, 'Technology makes our lives easier.', '2026-03-02 07:52:37'),
(37, 'speech_to_text', 'Read clearly.', 'Speak the sentence shown below.', NULL, NULL, NULL, NULL, 'Practice makes a man perfect.', '2026-03-02 07:52:37'),
(38, 'speech_to_text', 'Read clearly.', 'Speak the sentence shown below.', NULL, NULL, NULL, NULL, 'Hard work always pays off in the end.', '2026-03-02 07:52:37');

-- --------------------------------------------------------

--
-- Table structure for table `company_questions`
--

CREATE TABLE `company_questions` (
  `id` int(11) NOT NULL,
  `company` varchar(255) NOT NULL,
  `title` varchar(255) NOT NULL,
  `difficulty` varchar(50) NOT NULL,
  `description` text NOT NULL,
  `constraints` text DEFAULT NULL,
  `input_format` text DEFAULT NULL,
  `created_at` timestamp NOT NULL DEFAULT current_timestamp(),
  `sample_input` text DEFAULT NULL,
  `sample_output` text DEFAULT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data for table `company_questions`
--

INSERT INTO `company_questions` (`id`, `company`, `title`, `difficulty`, `description`, `constraints`, `input_format`, `created_at`, `sample_input`, `sample_output`) VALUES
(1, 'google', 'arrays reversal', 'Easy', 'find palindrome', 'n_72929<{', 'madam', '2026-02-25 04:59:31', NULL, NULL),
(2, 'woikhh', 'array', 'easy', 'find sum of array', 'ffc', '898', '2026-03-15 15:11:50', '898', '87'),
(3, 'tcs', 'arrays', 'easy', 'qeheuacyio u', 'asducgia', '4', '2026-03-16 02:52:06', '4', '1');

-- --------------------------------------------------------

--
-- Table structure for table `higher_edu_test_results`
--

CREATE TABLE `higher_edu_test_results` (
  `id` int(11) NOT NULL,
  `student_id` int(11) DEFAULT NULL,
  `test_id` int(11) DEFAULT NULL,
  `marks` float DEFAULT NULL,
  `total_marks` float DEFAULT NULL,
  `created_at` timestamp NULL DEFAULT current_timestamp()
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data for table `higher_edu_test_results`
--

INSERT INTO `higher_edu_test_results` (`id`, `student_id`, `test_id`, `marks`, `total_marks`, `created_at`) VALUES
(1, 1, 16, 1, 5, '2026-02-27 08:19:13'),
(2, 1, 16, 2, 5, '2026-02-27 08:28:00'),
(3, 1, 16, 2, 5, '2026-02-27 09:01:31'),
(4, 1, 16, 1, 5, '2026-03-02 02:58:32'),
(5, 12, 21, 0, 2, '2026-03-16 05:24:28'),
(6, 12, 21, 0, 2, '2026-03-23 06:06:12'),
(7, 12, 21, 0, 2, '2026-03-23 06:06:29'),
(8, 12, 21, 0, 2, '2026-03-23 06:06:48'),
(9, 12, 21, 0, 2, '2026-03-23 06:07:16'),
(10, 12, 21, 0, 2, '2026-03-23 06:07:29'),
(11, 12, 21, 1, 2, '2026-03-23 06:11:49');

-- --------------------------------------------------------

--
-- Table structure for table `join_requests`
--

CREATE TABLE `join_requests` (
  `id` int(11) NOT NULL,
  `student_id` int(11) NOT NULL,
  `faculty_id` int(11) NOT NULL,
  `status` enum('PENDING','APPROVED','REJECTED') DEFAULT 'PENDING',
  `request_type` enum('MENTORSHIP','CLASS') NOT NULL,
  `created_at` timestamp NOT NULL DEFAULT current_timestamp()
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data for table `join_requests`
--

INSERT INTO `join_requests` (`id`, `student_id`, `faculty_id`, `status`, `request_type`, `created_at`) VALUES
(2, 5, 6, 'APPROVED', 'MENTORSHIP', '2026-02-24 05:16:55'),
(3, 5, 6, 'REJECTED', 'CLASS', '2026-02-24 05:16:55'),
(23, 5, 10, 'PENDING', 'CLASS', '2026-03-13 04:44:06'),
(27, 5, 6, 'REJECTED', 'CLASS', '2026-03-15 02:44:18'),
(28, 5, 11, 'PENDING', 'CLASS', '2026-03-15 02:44:21'),
(30, 5, 10, 'PENDING', 'MENTORSHIP', '2026-03-23 07:02:00');

-- --------------------------------------------------------

--
-- Table structure for table `leaderboard`
--

CREATE TABLE `leaderboard` (
  `id` int(11) NOT NULL,
  `register_number` varchar(50) NOT NULL,
  `name` varchar(100) NOT NULL,
  `score` int(11) NOT NULL DEFAULT 0
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

-- --------------------------------------------------------

--
-- Table structure for table `mentees`
--

CREATE TABLE `mentees` (
  `id` int(11) NOT NULL,
  `faculty_id` int(11) NOT NULL,
  `student_id` int(11) NOT NULL,
  `joined_at` timestamp NOT NULL DEFAULT current_timestamp()
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

-- --------------------------------------------------------

--
-- Table structure for table `mock_tests`
--

CREATE TABLE `mock_tests` (
  `id` int(11) NOT NULL,
  `faculty_id` int(11) NOT NULL,
  `title` varchar(255) NOT NULL,
  `category` varchar(50) DEFAULT 'Placement',
  `duration_minutes` int(11) NOT NULL,
  `created_at` timestamp NOT NULL DEFAULT current_timestamp()
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data for table `mock_tests`
--

INSERT INTO `mock_tests` (`id`, `faculty_id`, `title`, `category`, `duration_minutes`, `created_at`) VALUES
(20, 1, 'compet', 'Placement', 10, '2026-03-16 04:08:55'),
(21, 6, 'gateway', 'Higher Education', 22, '2026-03-16 05:04:57');

-- --------------------------------------------------------

--
-- Table structure for table `mock_test_questions`
--

CREATE TABLE `mock_test_questions` (
  `id` int(11) NOT NULL,
  `test_id` int(11) NOT NULL,
  `module_name` varchar(150) DEFAULT NULL,
  `question_text` text NOT NULL,
  `option_a` varchar(255) NOT NULL,
  `option_b` varchar(255) NOT NULL,
  `option_c` varchar(255) NOT NULL,
  `option_d` varchar(255) NOT NULL,
  `correct_option` char(1) NOT NULL,
  `difficulty` varchar(20) DEFAULT NULL,
  `explanation` text DEFAULT NULL,
  `question_type` enum('MCQ','CODING') DEFAULT 'MCQ',
  `sample_input` text DEFAULT NULL,
  `sample_output` text DEFAULT NULL,
  `constraints` text DEFAULT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data for table `mock_test_questions`
--

INSERT INTO `mock_test_questions` (`id`, `test_id`, `module_name`, `question_text`, `option_a`, `option_b`, `option_c`, `option_d`, `correct_option`, `difficulty`, `explanation`, `question_type`, `sample_input`, `sample_output`, `constraints`) VALUES
(101, 20, 'logical', 'What number comes next in the following sequence: 3, 6, 9, 12, ?', '14', '15', '16', '18', 'B', 'EASY', 'The sequence is an arithmetic progression where each subsequent number is obtained by adding 3 to the previous number. Following this pattern, 12 + 3 = 15.', 'MCQ', '', '', ''),
(102, 21, 'Operating System', 'What is the primary function of an operating system?', 'To provide word processing capabilities.', 'To manage computer hardware and software resources.', 'To develop web applications.', 'To design graphic interfaces.', 'B', 'EASY', 'The primary function of an operating system is to manage all the hardware and software resources of the computer system, providing a platform for applications to run and users to interact.', 'MCQ', NULL, NULL, NULL),
(103, 21, 'Operating System', 'Which of the following conditions is NOT one of the Coffman conditions necessary for a deadlock to occur?', 'Mutual Exclusion', 'Hold and Wait', 'No Preemption', 'Resource Preallocation', 'D', 'HARD', 'The four necessary conditions for a deadlock, also known as Coffman conditions, are Mutual Exclusion, Hold and Wait, No Preemption, and Circular Wait. Resource Preallocation is not one of these conditions; in fact, strategies like resource preallocation can be used to prevent deadlocks by violating the Hold and Wait condition.', 'MCQ', NULL, NULL, NULL);

-- --------------------------------------------------------

--
-- Table structure for table `password_resets`
--

CREATE TABLE `password_resets` (
  `id` int(11) NOT NULL,
  `email` varchar(100) NOT NULL,
  `otp` varchar(6) NOT NULL,
  `expires_at` datetime NOT NULL,
  `created_at` datetime DEFAULT current_timestamp()
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data for table `password_resets`
--

INSERT INTO `password_resets` (`id`, `email`, `otp`, `expires_at`, `created_at`) VALUES
(1, 'alexneeruganti.2004@gmail.com', '745278', '2026-02-25 10:16:34', '2026-02-25 10:06:34'),
(2, 'narasapuramalex0615.sse@saveetha.com', '862038', '2026-02-25 10:17:47', '2026-02-25 10:07:47');

-- --------------------------------------------------------

--
-- Table structure for table `questions`
--

CREATE TABLE `questions` (
  `id` int(11) NOT NULL,
  `category` varchar(50) DEFAULT NULL,
  `difficulty` varchar(50) DEFAULT NULL,
  `question_text` text DEFAULT NULL,
  `option1` text DEFAULT NULL,
  `option2` text DEFAULT NULL,
  `option3` text DEFAULT NULL,
  `option4` text DEFAULT NULL,
  `correct_answer` text DEFAULT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data for table `questions`
--

INSERT INTO `questions` (`id`, `category`, `difficulty`, `question_text`, `option1`, `option2`, `option3`, `option4`, `correct_answer`) VALUES
(1, 'technical', 'hard', 'What does the \'I\' in ACID (Atomicity, Consistency, Isolation, Durability) database transactions specifically refer to?', 'Integrity', 'Indexation', 'Isolation', 'Immutability', 'Isolation'),
(2, 'technical', 'hard', 'In distributed systems, which consistency model guarantees that if a process reads a value, it will always read the most recently written value?', 'Eventual Consistency', 'Causal Consistency', 'Strong Consistency', 'Read-Your-Writes Consistency', 'Strong Consistency'),
(3, 'technical', 'hard', 'Which of the following describes the \'phantom problem\' in database concurrency control?', 'A transaction reads uncommitted changes from another transaction.', 'A transaction writes over changes made by another committed transaction.', 'A transaction re-executes a query and finds rows that satisfy a WHERE clause that were not present previously.', 'A transaction performs calculations on inconsistent data.', 'A transaction re-executes a query and finds rows that satisfy a WHERE clause that were not present previously.'),
(4, 'technical', 'hard', 'What is the primary characteristic that distinguishes a Turing machine from a finite state automaton?', 'Its ability to process real-time inputs.', 'Its unbounded memory tape.', 'Its fixed set of states.', 'Its non-deterministic transitions.', 'Its unbounded memory tape.'),
(5, 'technical', 'hard', 'In computer architecture, what is \'cache coherency\' primarily concerned with?', 'Ensuring all CPU caches store the same data as main memory.', 'Maintaining data consistency across multiple caches in a multiprocessor system.', 'Optimizing cache hit rates by prefetching data.', 'Reducing the latency of memory access by using faster cache types.', 'Maintaining data consistency across multiple caches in a multiprocessor system.'),
(6, 'technical', 'medium', 'Which OSI model layer is responsible for the logical addressing (IP addresses) and routing of data packets across different networks?', 'Physical Layer', 'Data Link Layer', 'Network Layer', 'Transport Layer', 'Network Layer'),
(7, 'technical', 'medium', 'What is the primary purpose of a \'mutex\' in concurrent programming?', 'To signal the completion of a task.', 'To allow multiple threads to access a shared resource simultaneously.', 'To ensure exclusive access to a shared resource by only one thread at a time.', 'To prioritize threads based on their execution time.', 'To ensure exclusive access to a shared resource by only one thread at a time.'),
(8, 'technical', 'medium', 'In object-oriented programming, what concept allows objects of different classes to be treated as objects of a common superclass?', 'Encapsulation', 'Inheritance', 'Polymorphism', 'Abstraction', 'Polymorphism'),
(9, 'technical', 'easy', 'What does HTML stand for?', 'HyperText Markup Language', 'Hyperlink and Text Markup Language', 'High-level Text Machine Language', 'Home Tool Markup Language', 'HyperText Markup Language'),
(10, 'technical', 'easy', 'Which component of a computer is often referred to as its \'brain\'?', 'RAM', 'Hard Drive', 'CPU', 'GPU', 'CPU'),
(11, 'aptitude', 'easy', 'What comes next in the sequence: 2, 4, 6, 8, ?', '9', '10', '11', '12', '10'),
(12, 'aptitude', 'easy', 'Finger is to Hand as Toe is to ?', 'Foot', 'Leg', 'Arm', 'Knee', 'Foot'),
(13, 'aptitude', 'medium', 'What comes next in the sequence: 3, 7, 15, 31, ?', '59', '63', '65', '67', '63'),
(14, 'aptitude', 'medium', 'A man walks 10 km North, then 5 km East, then 10 km South. How far and in which direction is he from his starting point?', '10 km East', '5 km West', '5 km East', '10 km North', '5 km East'),
(15, 'aptitude', 'medium', 'If \'BIRD\' is coded as \'CJSF\', how is \'FISH\' coded?', 'GKTI', 'GHSI', 'GJTI', 'FIHT', 'GJTI'),
(16, 'aptitude', 'hard', 'Six friends A, B, C, D, E, F are sitting in a circle facing the center. A is to the immediate left of B. C is between E and F. D is to the immediate right of F. Who is sitting to the immediate right of A?', 'C', 'D', 'E', 'F', 'E'),
(17, 'aptitude', 'hard', 'What comes next in the sequence: 1, 2, 6, 21, 88, ?', '440', '445', '450', '455', '445'),
(18, 'aptitude', 'hard', 'Statement: \'Our company has decided to reduce the workforce by 10% to cut costs and improve profitability.\' Which of the following assumptions is implicit in the statement?', 'The company is currently not profitable.', 'The reduction in workforce will necessarily lead to increased profitability.', 'The company believes that the current workforce is inefficient or redundant.', 'There will be no negative impact on the remaining employees\' morale.', 'The company believes that the current workforce is inefficient or redundant.'),
(19, 'aptitude', 'hard', 'Three friends, P, Q, and R, each have a different favorite color among Red, Blue, and Green, and a different favorite animal among Cat, Dog, and Fish. 1. P does not like Blue. 2. The person who likes Dog likes Green. 3. R does not like Red. 4. Q does not like Fish. What is R\'s favorite color?', 'Red', 'Blue', 'Green', 'Cannot be determined', 'Blue'),
(20, 'aptitude', 'hard', 'A train running at 72 km/hr crosses a platform 250 meters long in 26 seconds. How long is the train?', '270 meters', '280 meters', '290 meters', '300 meters', '270 meters'),
(21, 'math', 'easy', 'What is 5 + 3?', '7', '8', '9', '10', '8'),
(22, 'math', 'easy', 'What is 5 + 3?', '7', '8', '9', '10', '8'),
(23, 'Java', 'Easy', 'Which keyword is used to inherit a class in Java?', 'this', 'super', 'extends', 'implements', 'extends'),
(24, 'Java', 'Easy', 'Which method is the entry point of a Java program?', 'start()', 'run()', 'main()', 'init()', 'main()'),
(25, 'Java', 'Easy', 'Which of these is not a Java primitive type?', 'int', 'float', 'String', 'char', 'String'),
(26, 'Java', 'Easy', 'Which company developed Java?', 'Microsoft', 'Sun Microsystems', 'Google', 'IBM', 'Sun Microsystems'),
(27, 'Java', 'Easy', 'Which keyword creates an object in Java?', 'new', 'create', 'object', 'class', 'new'),
(28, 'Java', 'Easy', 'Which collection does not allow duplicates?', 'List', 'Set', 'ArrayList', 'Vector', 'Set'),
(29, 'Java', 'Easy', 'Which package contains Scanner class?', 'java.util', 'java.io', 'java.lang', 'java.net', 'java.util'),
(30, 'Java', 'Easy', 'Which loop runs at least once?', 'for', 'while', 'do while', 'foreach', 'do while'),
(31, 'Java', 'Easy', 'Which keyword prevents inheritance?', 'private', 'static', 'final', 'protected', 'final'),
(32, 'Java', 'Easy', 'Java supports which programming paradigm?', 'Procedural', 'Object Oriented', 'Functional', 'Assembly', 'Object Oriented'),
(33, 'C++', 'Easy', 'Who invented C++?', 'Dennis Ritchie', 'Bjarne Stroustrup', 'James Gosling', 'Ken Thompson', 'Bjarne Stroustrup'),
(34, 'C++', 'Easy', 'Which symbol is used for scope resolution?', '.', '->', '::', ':', '::'),
(35, 'C++', 'Easy', 'Which function is the starting point of C++ program?', 'start()', 'run()', 'main()', 'init()', 'main()'),
(36, 'C++', 'Easy', 'Which keyword declares constant variables?', 'constant', 'const', 'define', 'final', 'const'),
(37, 'C++', 'Easy', 'Which operator allocates memory dynamically?', 'malloc', 'alloc', 'new', 'create', 'new'),
(38, 'C++', 'Easy', 'Which header is used for input output?', 'stdio.h', 'iostream', 'stdlib.h', 'string.h', 'iostream'),
(39, 'C++', 'Easy', 'Function overloading is an example of?', 'Encapsulation', 'Polymorphism', 'Inheritance', 'Abstraction', 'Polymorphism'),
(40, 'C++', 'Easy', 'Which loop executes at least once?', 'for', 'while', 'do while', 'foreach', 'do while'),
(41, 'C++', 'Easy', 'Which OOP concept hides data?', 'Inheritance', 'Encapsulation', 'Polymorphism', 'Overloading', 'Encapsulation'),
(42, 'C++', 'Easy', 'Which operator accesses pointer members?', '.', '->', '::', '*', '->'),
(43, 'Python', 'Easy', 'Who developed Python?', 'Dennis Ritchie', 'Guido van Rossum', 'James Gosling', 'Bjarne Stroustrup', 'Guido van Rossum'),
(44, 'Python', 'Easy', 'Which keyword defines a function?', 'function', 'def', 'define', 'func', 'def'),
(45, 'Python', 'Easy', 'Which data type is immutable?', 'List', 'Dictionary', 'Tuple', 'Set', 'Tuple'),
(46, 'Python', 'Easy', 'Which symbol starts a comment?', '//', '#', '/* */', '--', '#'),
(47, 'Python', 'Easy', 'Which function prints output?', 'echo()', 'display()', 'print()', 'show()', 'print()'),
(48, 'Python', 'Easy', 'Which operator means power?', '^', '**', '//', '%%', '**'),
(49, 'Python', 'Easy', 'Which structure stores key-value pairs?', 'List', 'Tuple', 'Dictionary', 'Set', 'Dictionary'),
(50, 'Python', 'Easy', 'Which keyword handles exceptions?', 'try', 'catch', 'error', 'handle', 'try'),
(51, 'Python', 'Easy', 'Which function returns length?', 'size()', 'count()', 'len()', 'length()', 'len()'),
(52, 'Python', 'Easy', 'Which keyword defines a class?', 'object', 'define', 'class', 'struct', 'class'),
(53, 'OS', 'Easy', 'What does OS stand for?', 'Open System', 'Operating System', 'Order System', 'Optical System', 'Operating System'),
(54, 'OS', 'Easy', 'Which scheduling uses time slicing?', 'FCFS', 'SJF', 'Round Robin', 'Priority', 'Round Robin'),
(55, 'OS', 'Easy', 'Which memory is fastest?', 'RAM', 'Cache', 'ROM', 'Hard Disk', 'Cache'),
(56, 'OS', 'Easy', 'Which OS is open source?', 'Windows', 'Linux', 'MacOS', 'DOS', 'Linux'),
(57, 'OS', 'Easy', 'Which manages hardware resources?', 'Compiler', 'Interpreter', 'Operating System', 'Assembler', 'Operating System'),
(58, 'OS', 'Easy', 'Which algorithm avoids deadlock?', 'Banker Algorithm', 'FIFO', 'LIFO', 'Paging', 'Banker Algorithm'),
(59, 'OS', 'Easy', 'Which technique avoids fragmentation?', 'Paging', 'Segmentation', 'Swapping', 'Buffering', 'Paging'),
(60, 'OS', 'Easy', 'Which OS is made by Microsoft?', 'Linux', 'Ubuntu', 'Windows', 'Unix', 'Windows'),
(61, 'OS', 'Easy', 'Which algorithm selects shortest job?', 'SJF', 'FCFS', 'Round Robin', 'Priority', 'SJF'),
(62, 'OS', 'Easy', 'Which state means process waiting for CPU?', 'Running', 'Ready', 'Blocked', 'Terminated', 'Ready'),
(63, 'Java', 'Easy', 'Which keyword is used to inherit a class in Java?', 'this', 'super', 'extends', 'implements', 'extends'),
(64, 'Java', 'Easy', 'Which method is the entry point of a Java program?', 'start()', 'run()', 'main()', 'init()', 'main()'),
(65, 'Java', 'Easy', 'Which of these is not a Java primitive type?', 'int', 'float', 'String', 'char', 'String'),
(66, 'Java', 'Easy', 'Which company developed Java?', 'Microsoft', 'Sun Microsystems', 'Google', 'IBM', 'Sun Microsystems'),
(67, 'Java', 'Easy', 'Which keyword creates an object in Java?', 'new', 'create', 'object', 'class', 'new'),
(68, 'Java', 'Easy', 'Which collection does not allow duplicates?', 'List', 'Set', 'ArrayList', 'Vector', 'Set'),
(69, 'Java', 'Easy', 'Which package contains Scanner class?', 'java.util', 'java.io', 'java.lang', 'java.net', 'java.util'),
(70, 'Java', 'Easy', 'Which loop runs at least once?', 'for', 'while', 'do while', 'foreach', 'do while'),
(71, 'Java', 'Easy', 'Which keyword prevents inheritance?', 'private', 'static', 'final', 'protected', 'final'),
(72, 'Java', 'Easy', 'Java supports which programming paradigm?', 'Procedural', 'Object Oriented', 'Functional', 'Assembly', 'Object Oriented'),
(73, 'C++', 'Easy', 'Who invented C++?', 'Dennis Ritchie', 'Bjarne Stroustrup', 'James Gosling', 'Ken Thompson', 'Bjarne Stroustrup'),
(74, 'C++', 'Easy', 'Which symbol is used for scope resolution?', '.', '->', '::', ':', '::'),
(75, 'C++', 'Easy', 'Which function is the starting point of C++ program?', 'start()', 'run()', 'main()', 'init()', 'main()'),
(76, 'C++', 'Easy', 'Which keyword declares constant variables?', 'constant', 'const', 'define', 'final', 'const'),
(77, 'C++', 'Easy', 'Which operator allocates memory dynamically?', 'malloc', 'alloc', 'new', 'create', 'new'),
(78, 'C++', 'Easy', 'Which header is used for input output?', 'stdio.h', 'iostream', 'stdlib.h', 'string.h', 'iostream'),
(79, 'C++', 'Easy', 'Function overloading is an example of?', 'Encapsulation', 'Polymorphism', 'Inheritance', 'Abstraction', 'Polymorphism'),
(80, 'C++', 'Easy', 'Which loop executes at least once?', 'for', 'while', 'do while', 'foreach', 'do while'),
(81, 'C++', 'Easy', 'Which OOP concept hides data?', 'Inheritance', 'Encapsulation', 'Polymorphism', 'Overloading', 'Encapsulation'),
(82, 'C++', 'Easy', 'Which operator accesses pointer members?', '.', '->', '::', '*', '->'),
(83, 'Python', 'Easy', 'Who developed Python?', 'Dennis Ritchie', 'Guido van Rossum', 'James Gosling', 'Bjarne Stroustrup', 'Guido van Rossum'),
(84, 'Python', 'Easy', 'Which keyword defines a function?', 'function', 'def', 'define', 'func', 'def'),
(85, 'Python', 'Easy', 'Which data type is immutable?', 'List', 'Dictionary', 'Tuple', 'Set', 'Tuple'),
(86, 'Python', 'Easy', 'Which symbol starts a comment?', '//', '#', '/* */', '--', '#'),
(87, 'Python', 'Easy', 'Which function prints output?', 'echo()', 'display()', 'print()', 'show()', 'print()'),
(88, 'Python', 'Easy', 'Which operator means power?', '^', '**', '//', '%%', '**'),
(89, 'Python', 'Easy', 'Which structure stores key-value pairs?', 'List', 'Tuple', 'Dictionary', 'Set', 'Dictionary'),
(90, 'Python', 'Easy', 'Which keyword handles exceptions?', 'try', 'catch', 'error', 'handle', 'try'),
(91, 'Python', 'Easy', 'Which function returns length?', 'size()', 'count()', 'len()', 'length()', 'len()'),
(92, 'Python', 'Easy', 'Which keyword defines a class?', 'object', 'define', 'class', 'struct', 'class'),
(93, 'OS', 'Easy', 'What does OS stand for?', 'Open System', 'Operating System', 'Order System', 'Optical System', 'Operating System'),
(94, 'OS', 'Easy', 'Which scheduling uses time slicing?', 'FCFS', 'SJF', 'Round Robin', 'Priority', 'Round Robin'),
(95, 'OS', 'Easy', 'Which memory is fastest?', 'RAM', 'Cache', 'ROM', 'Hard Disk', 'Cache'),
(96, 'OS', 'Easy', 'Which OS is open source?', 'Windows', 'Linux', 'MacOS', 'DOS', 'Linux'),
(97, 'OS', 'Easy', 'Which manages hardware resources?', 'Compiler', 'Interpreter', 'Operating System', 'Assembler', 'Operating System'),
(98, 'OS', 'Easy', 'Which algorithm avoids deadlock?', 'Banker Algorithm', 'FIFO', 'LIFO', 'Paging', 'Banker Algorithm'),
(99, 'OS', 'Easy', 'Which technique avoids fragmentation?', 'Paging', 'Segmentation', 'Swapping', 'Buffering', 'Paging'),
(100, 'OS', 'Easy', 'Which OS is made by Microsoft?', 'Linux', 'Ubuntu', 'Windows', 'Unix', 'Windows'),
(101, 'OS', 'Easy', 'Which algorithm selects shortest job?', 'SJF', 'FCFS', 'Round Robin', 'Priority', 'SJF'),
(102, 'OS', 'Easy', 'Which state means process waiting for CPU?', 'Running', 'Ready', 'Blocked', 'Terminated', 'Ready');

-- --------------------------------------------------------

--
-- Table structure for table `resources`
--

CREATE TABLE `resources` (
  `id` int(11) NOT NULL,
  `faculty_id` int(11) NOT NULL,
  `title` varchar(255) NOT NULL,
  `description` text DEFAULT NULL,
  `tags` varchar(255) DEFAULT NULL,
  `resource_type` varchar(50) NOT NULL,
  `file_link` varchar(500) DEFAULT NULL,
  `created_at` timestamp NOT NULL DEFAULT current_timestamp(),
  `category` varchar(50) DEFAULT 'Placement'
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data for table `resources`
--

INSERT INTO `resources` (`id`, `faculty_id`, `title`, `description`, `tags`, `resource_type`, `file_link`, `created_at`, `category`) VALUES
(9, 1, 'Youtube', 'learn and try', 'dsa', 'VIDEO', 'https://youtu.be/dtTW_Z72Bwg?si=iMiIFUkRkUWCwzwK', '2026-02-24 08:58:49', 'Placement'),
(10, 1, 'Dsa notebook', 'arthuor is king', 'areeays', 'NOTES', 'http://10.63.246.213:5000/static/uploads/1771992592_upload_temp.pdf', '2026-02-25 04:09:52', 'Placement'),
(11, 1, 'Kidvskat', 'omgea', 'arrays suze', 'NOTES', 'http://10.63.246.22:5000/static/uploads/1772508761_upload_temp.pdf', '2026-03-03 03:32:41', 'Higher Education'),
(12, 1, 'Example', 'read and write this', 'form', 'NOTES', 'http://10.66.243.6:5000/static/uploads/1773202862_upload_temp.pdf', '2026-03-11 04:21:02', 'Placement'),
(13, 1, 'Topic on micro', 'read and answer properly', 'admit card', 'NOTES', 'http://10.66.243.6:5000/static/uploads/1773203443_upload_temp.pdf', '2026-03-11 04:30:43', 'Placement'),
(17, 6, 'tcs interview questions', '', 'dsa', 'NOTES', 'http://127.0.0.1:5000/static/uploads/1773558108_Alex_Resume_Self.pdf', '2026-03-15 07:01:48', 'Placement');

-- --------------------------------------------------------

--
-- Table structure for table `resume_reviews`
--

CREATE TABLE `resume_reviews` (
  `id` int(11) NOT NULL,
  `student_id` int(11) NOT NULL,
  `mentor_id` int(11) NOT NULL,
  `resume_url` varchar(500) NOT NULL,
  `status` varchar(50) DEFAULT 'PENDING',
  `feedback` text DEFAULT NULL,
  `created_at` timestamp NOT NULL DEFAULT current_timestamp()
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data for table `resume_reviews`
--

INSERT INTO `resume_reviews` (`id`, `student_id`, `mentor_id`, `resume_url`, `status`, `feedback`, `created_at`) VALUES
(1, 5, 6, 'http://10.63.246.213:5000/static/uploads/1771991631_resume_upload_1771991632029.pdf', 'APPROVED', 'Looks great! Approved.', '2026-02-25 03:53:51'),
(2, 5, 6, 'http://10.63.246.213:5000/static/uploads/1771992222_resume_upload_1771992223719.pdf', 'APPROVED', 'Looks great! Approved.', '2026-02-25 04:03:42'),
(3, 5, 6, 'http://10.63.246.22:5000/static/uploads/1772508148_resume_upload_1772508148240.pdf', 'APPROVED', 'Looks great! Approved.', '2026-03-03 03:22:28'),
(4, 5, 6, '/resume/view/5', 'PENDING', NULL, '2026-03-23 06:53:03');

-- --------------------------------------------------------

--
-- Table structure for table `student_resumes`
--

CREATE TABLE `student_resumes` (
  `id` int(11) NOT NULL,
  `student_id` int(11) NOT NULL,
  `resume_data` longtext NOT NULL,
  `template_name` varchar(100) NOT NULL,
  `updated_at` timestamp NOT NULL DEFAULT current_timestamp() ON UPDATE current_timestamp()
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

-- --------------------------------------------------------

--
-- Table structure for table `testimonials`
--

CREATE TABLE `testimonials` (
  `id` int(11) NOT NULL,
  `student_id` int(11) NOT NULL,
  `content` text NOT NULL,
  `created_at` timestamp NOT NULL DEFAULT current_timestamp()
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data for table `testimonials`
--

INSERT INTO `testimonials` (`id`, `student_id`, `content`, `created_at`) VALUES
(1, 5, 'I am overwhelmed', '2026-03-02 07:09:50');

-- --------------------------------------------------------

--
-- Table structure for table `test_results`
--

CREATE TABLE `test_results` (
  `id` int(11) NOT NULL,
  `student_id` int(11) DEFAULT NULL,
  `test_id` int(11) DEFAULT NULL,
  `marks` int(11) DEFAULT NULL,
  `total_marks` int(11) DEFAULT NULL,
  `created_at` timestamp NOT NULL DEFAULT current_timestamp()
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data for table `test_results`
--

INSERT INTO `test_results` (`id`, `student_id`, `test_id`, `marks`, `total_marks`, `created_at`) VALUES
(1, 1, 12, 0, 1, '2026-02-26 04:50:30'),
(2, 1, 13, 0, 2, '2026-02-26 05:00:02'),
(3, 1, 14, 2, 15, '2026-02-26 05:10:28'),
(4, 1, 15, 0, 1, '2026-02-26 05:21:28'),
(5, 1, 16, 1, 5, '2026-02-26 09:20:47'),
(6, 1, 17, 2, 10, '2026-03-13 09:01:31'),
(7, 9, 18, 1, 3, '2026-03-14 03:41:17'),
(8, 9, 19, 0, 4, '2026-03-14 04:02:53'),
(9, 1, 19, 1, 4, '2026-03-15 02:44:54'),
(10, 1, 19, 2, 4, '2026-03-15 02:45:50'),
(11, 1, 20, 0, 1, '2026-03-16 04:09:13');

-- --------------------------------------------------------

--
-- Table structure for table `users`
--

CREATE TABLE `users` (
  `id` int(11) NOT NULL,
  `name` varchar(100) NOT NULL,
  `register_number` varchar(50) NOT NULL,
  `email` varchar(100) NOT NULL,
  `password` varchar(255) NOT NULL,
  `age` int(11) DEFAULT NULL,
  `gender` varchar(20) DEFAULT NULL,
  `department` varchar(100) DEFAULT NULL,
  `role` varchar(50) DEFAULT NULL,
  `profile_pic` longtext DEFAULT NULL,
  `phone` varchar(15) DEFAULT NULL,
  `otp` varchar(11) NOT NULL,
  `otp_expiry` datetime DEFAULT NULL,
  `status` varchar(20) DEFAULT 'Active',
  `placement_status` varchar(50) DEFAULT 'Not Placed'
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data for table `users`
--

INSERT INTO `users` (`id`, `name`, `register_number`, `email`, `password`, `age`, `gender`, `department`, `role`, `profile_pic`, `phone`, `otp`, `otp_expiry`, `status`, `placement_status`) VALUES
(1, 'Alex', 'admin0000', 'alexneeruganti.2004@gmail.com', '123123', 20, 'm', 'ADMINISTRATION', 'ADMIN', '/static/uploads/user_1_1772515058_upload_profile.jpg', NULL, '857444', '2026-03-11 12:43:06', 'Active', 'Not Placed'),
(5, 'NEERUGANTI ALEX', '192210615', 'narasapuramalex0615.sse@saveetha.com', '192210615', 20, 'M', 'Cse', 'Student', '/static/uploads/user_5_1773203497_upload_profile.jpg', NULL, '0', NULL, 'Active', 'Placed'),
(6, 'Raja', 'sse192210', 'alexfaculty@gmail.ckm', '123456', 22, 'M', 'Cse', 'Faculty', '/static/uploads/user_6_1773458703_upload_profile.jpg', NULL, '0', NULL, 'Active', 'Not Placed'),
(7, 'micheal', '123456789', 'alexsaveetha0615@gmail.com', '0000', 25, 'F', 'ECE', 'Student', NULL, NULL, '', NULL, 'Active', 'Not Placed'),
(8, 'kishore', '192210614', 'kishore@gmail.com', '192210614', NULL, NULL, NULL, 'Placement Student', NULL, NULL, '', NULL, 'Active', 'Not Placed'),
(9, 'luffy', '192210616', 'luffy@gmail.com', '192210616', NULL, NULL, NULL, 'Placement Student', NULL, NULL, '', NULL, 'Active', 'Not Placed'),
(10, 'kevin', 'sse192211', 'kevin@gmail.com', '1234123', NULL, NULL, 'CSE', 'Faculty', NULL, NULL, '', NULL, 'Active', 'Not Placed'),
(11, 'zoro', 'sse192212', 'zoro@gmail.com', '123321', NULL, NULL, 'ECE', 'Faculty', NULL, NULL, '', NULL, 'Active', 'Not Placed'),
(12, 'laura', 'h192210615', 'laura123@gmail.com', '123123', 23, 'Female', 'cse', 'Higher Education', NULL, NULL, '', NULL, 'Active', 'Not Placed');

--
-- Indexes for dumped tables
--

--
-- Indexes for table `announcements`
--
ALTER TABLE `announcements`
  ADD PRIMARY KEY (`id`);

--
-- Indexes for table `app_settings`
--
ALTER TABLE `app_settings`
  ADD PRIMARY KEY (`id`);

--
-- Indexes for table `class_students`
--
ALTER TABLE `class_students`
  ADD PRIMARY KEY (`id`),
  ADD UNIQUE KEY `unique_class_enrollment` (`faculty_id`,`student_id`),
  ADD KEY `student_id` (`student_id`);

--
-- Indexes for table `coding_challenges`
--
ALTER TABLE `coding_challenges`
  ADD PRIMARY KEY (`id`),
  ADD KEY `test_id` (`test_id`);

--
-- Indexes for table `communication_exercises`
--
ALTER TABLE `communication_exercises`
  ADD PRIMARY KEY (`id`);

--
-- Indexes for table `company_questions`
--
ALTER TABLE `company_questions`
  ADD PRIMARY KEY (`id`);

--
-- Indexes for table `higher_edu_test_results`
--
ALTER TABLE `higher_edu_test_results`
  ADD PRIMARY KEY (`id`);

--
-- Indexes for table `join_requests`
--
ALTER TABLE `join_requests`
  ADD PRIMARY KEY (`id`),
  ADD KEY `student_id` (`student_id`),
  ADD KEY `faculty_id` (`faculty_id`);

--
-- Indexes for table `leaderboard`
--
ALTER TABLE `leaderboard`
  ADD PRIMARY KEY (`id`);

--
-- Indexes for table `mentees`
--
ALTER TABLE `mentees`
  ADD PRIMARY KEY (`id`),
  ADD UNIQUE KEY `unique_mentorship` (`faculty_id`,`student_id`),
  ADD KEY `student_id` (`student_id`);

--
-- Indexes for table `mock_tests`
--
ALTER TABLE `mock_tests`
  ADD PRIMARY KEY (`id`),
  ADD KEY `faculty_id` (`faculty_id`);

--
-- Indexes for table `mock_test_questions`
--
ALTER TABLE `mock_test_questions`
  ADD PRIMARY KEY (`id`),
  ADD KEY `test_id` (`test_id`);

--
-- Indexes for table `password_resets`
--
ALTER TABLE `password_resets`
  ADD PRIMARY KEY (`id`);

--
-- Indexes for table `questions`
--
ALTER TABLE `questions`
  ADD PRIMARY KEY (`id`);

--
-- Indexes for table `resources`
--
ALTER TABLE `resources`
  ADD PRIMARY KEY (`id`),
  ADD KEY `faculty_id` (`faculty_id`);

--
-- Indexes for table `resume_reviews`
--
ALTER TABLE `resume_reviews`
  ADD PRIMARY KEY (`id`),
  ADD KEY `student_id` (`student_id`),
  ADD KEY `mentor_id` (`mentor_id`);

--
-- Indexes for table `student_resumes`
--
ALTER TABLE `student_resumes`
  ADD PRIMARY KEY (`id`),
  ADD KEY `student_id` (`student_id`);

--
-- Indexes for table `testimonials`
--
ALTER TABLE `testimonials`
  ADD PRIMARY KEY (`id`),
  ADD KEY `student_id` (`student_id`);

--
-- Indexes for table `test_results`
--
ALTER TABLE `test_results`
  ADD PRIMARY KEY (`id`);

--
-- Indexes for table `users`
--
ALTER TABLE `users`
  ADD PRIMARY KEY (`id`),
  ADD UNIQUE KEY `register_number` (`register_number`),
  ADD UNIQUE KEY `email` (`email`);

--
-- AUTO_INCREMENT for dumped tables
--

--
-- AUTO_INCREMENT for table `class_students`
--
ALTER TABLE `class_students`
  MODIFY `id` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=4;

--
-- AUTO_INCREMENT for table `coding_challenges`
--
ALTER TABLE `coding_challenges`
  MODIFY `id` int(11) NOT NULL AUTO_INCREMENT;

--
-- AUTO_INCREMENT for table `communication_exercises`
--
ALTER TABLE `communication_exercises`
  MODIFY `id` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=39;

--
-- AUTO_INCREMENT for table `company_questions`
--
ALTER TABLE `company_questions`
  MODIFY `id` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=4;

--
-- AUTO_INCREMENT for table `higher_edu_test_results`
--
ALTER TABLE `higher_edu_test_results`
  MODIFY `id` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=12;

--
-- AUTO_INCREMENT for table `join_requests`
--
ALTER TABLE `join_requests`
  MODIFY `id` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=31;

--
-- AUTO_INCREMENT for table `leaderboard`
--
ALTER TABLE `leaderboard`
  MODIFY `id` int(11) NOT NULL AUTO_INCREMENT;

--
-- AUTO_INCREMENT for table `mentees`
--
ALTER TABLE `mentees`
  MODIFY `id` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=7;

--
-- AUTO_INCREMENT for table `mock_tests`
--
ALTER TABLE `mock_tests`
  MODIFY `id` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=22;

--
-- AUTO_INCREMENT for table `mock_test_questions`
--
ALTER TABLE `mock_test_questions`
  MODIFY `id` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=104;

--
-- AUTO_INCREMENT for table `password_resets`
--
ALTER TABLE `password_resets`
  MODIFY `id` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=3;

--
-- AUTO_INCREMENT for table `questions`
--
ALTER TABLE `questions`
  MODIFY `id` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=103;

--
-- AUTO_INCREMENT for table `resources`
--
ALTER TABLE `resources`
  MODIFY `id` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=18;

--
-- AUTO_INCREMENT for table `resume_reviews`
--
ALTER TABLE `resume_reviews`
  MODIFY `id` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=5;

--
-- AUTO_INCREMENT for table `student_resumes`
--
ALTER TABLE `student_resumes`
  MODIFY `id` int(11) NOT NULL AUTO_INCREMENT;

--
-- AUTO_INCREMENT for table `testimonials`
--
ALTER TABLE `testimonials`
  MODIFY `id` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=2;

--
-- AUTO_INCREMENT for table `test_results`
--
ALTER TABLE `test_results`
  MODIFY `id` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=12;

--
-- AUTO_INCREMENT for table `users`
--
ALTER TABLE `users`
  MODIFY `id` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=13;

--
-- Constraints for dumped tables
--

--
-- Constraints for table `class_students`
--
ALTER TABLE `class_students`
  ADD CONSTRAINT `class_students_ibfk_1` FOREIGN KEY (`faculty_id`) REFERENCES `users` (`id`) ON DELETE CASCADE,
  ADD CONSTRAINT `class_students_ibfk_2` FOREIGN KEY (`student_id`) REFERENCES `users` (`id`) ON DELETE CASCADE;

--
-- Constraints for table `coding_challenges`
--
ALTER TABLE `coding_challenges`
  ADD CONSTRAINT `coding_challenges_ibfk_1` FOREIGN KEY (`test_id`) REFERENCES `mock_tests` (`id`) ON DELETE CASCADE;

--
-- Constraints for table `join_requests`
--
ALTER TABLE `join_requests`
  ADD CONSTRAINT `join_requests_ibfk_1` FOREIGN KEY (`student_id`) REFERENCES `users` (`id`),
  ADD CONSTRAINT `join_requests_ibfk_2` FOREIGN KEY (`faculty_id`) REFERENCES `users` (`id`);

--
-- Constraints for table `mentees`
--
ALTER TABLE `mentees`
  ADD CONSTRAINT `mentees_ibfk_1` FOREIGN KEY (`faculty_id`) REFERENCES `users` (`id`) ON DELETE CASCADE,
  ADD CONSTRAINT `mentees_ibfk_2` FOREIGN KEY (`student_id`) REFERENCES `users` (`id`) ON DELETE CASCADE;

--
-- Constraints for table `mock_tests`
--
ALTER TABLE `mock_tests`
  ADD CONSTRAINT `mock_tests_ibfk_1` FOREIGN KEY (`faculty_id`) REFERENCES `users` (`id`) ON DELETE CASCADE;

--
-- Constraints for table `mock_test_questions`
--
ALTER TABLE `mock_test_questions`
  ADD CONSTRAINT `mock_test_questions_ibfk_1` FOREIGN KEY (`test_id`) REFERENCES `mock_tests` (`id`) ON DELETE CASCADE;

--
-- Constraints for table `resources`
--
ALTER TABLE `resources`
  ADD CONSTRAINT `resources_ibfk_1` FOREIGN KEY (`faculty_id`) REFERENCES `users` (`id`) ON DELETE CASCADE;

--
-- Constraints for table `resume_reviews`
--
ALTER TABLE `resume_reviews`
  ADD CONSTRAINT `resume_reviews_ibfk_1` FOREIGN KEY (`student_id`) REFERENCES `users` (`id`) ON DELETE CASCADE,
  ADD CONSTRAINT `resume_reviews_ibfk_2` FOREIGN KEY (`mentor_id`) REFERENCES `users` (`id`) ON DELETE CASCADE;

--
-- Constraints for table `student_resumes`
--
ALTER TABLE `student_resumes`
  ADD CONSTRAINT `student_resumes_ibfk_1` FOREIGN KEY (`student_id`) REFERENCES `users` (`id`) ON DELETE CASCADE;

--
-- Constraints for table `testimonials`
--
ALTER TABLE `testimonials`
  ADD CONSTRAINT `testimonials_ibfk_1` FOREIGN KEY (`student_id`) REFERENCES `users` (`id`);
COMMIT;

/*!40101 SET CHARACTER_SET_CLIENT=@OLD_CHARACTER_SET_CLIENT */;
/*!40101 SET CHARACTER_SET_RESULTS=@OLD_CHARACTER_SET_RESULTS */;
/*!40101 SET COLLATION_CONNECTION=@OLD_COLLATION_CONNECTION */;
