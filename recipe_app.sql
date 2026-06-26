-- phpMyAdmin SQL Dump
-- version 5.2.1
-- https://www.phpmyadmin.net/
--
-- Host: 127.0.0.1
-- Generation Time: Jun 10, 2026 at 01:15 PM
-- Server version: 10.4.32-MariaDB
-- PHP Version: 8.2.12

SET SQL_MODE = "NO_AUTO_VALUE_ON_ZERO";
START TRANSACTION;
SET time_zone = "+00:00";


/*!40101 SET @OLD_CHARACTER_SET_CLIENT=@@CHARACTER_SET_CLIENT */;
/*!40101 SET @OLD_CHARACTER_SET_RESULTS=@@CHARACTER_SET_RESULTS */;
/*!40101 SET @OLD_COLLATION_CONNECTION=@@COLLATION_CONNECTION */;
/*!40101 SET NAMES utf8mb4 */;

--
-- Database: `recipe_app`
--

-- --------------------------------------------------------

--
-- Table structure for table `categories`
--

CREATE TABLE `categories` (
  `id` int(11) NOT NULL,
  `name` varchar(255) NOT NULL,
  `description` text DEFAULT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data for table `categories`
--

INSERT INTO `categories` (`id`, `name`, `description`) VALUES
(1, 'Makanan Utama', 'Hidangan utama untuk makan siang atau malam'),
(2, 'Sarapan', 'Menu untuk memulai hari'),
(3, 'Dessert', 'Makanan pencuci mulut'),
(4, 'Minuman', 'Berbagai jenis minuman');

-- --------------------------------------------------------

--
-- Table structure for table `comments`
--

CREATE TABLE `comments` (
  `id` int(11) NOT NULL,
  `user_id` int(11) NOT NULL,
  `recipe_id` int(11) NOT NULL,
  `content` text NOT NULL,
  `created_at` datetime DEFAULT current_timestamp()
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

-- --------------------------------------------------------

--
-- Table structure for table `favorites`
--

CREATE TABLE `favorites` (
  `id` int(11) NOT NULL,
  `user_id` int(11) NOT NULL,
  `recipe_id` int(11) NOT NULL,
  `created_at` datetime DEFAULT current_timestamp()
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data for table `favorites`
--

INSERT INTO `favorites` (`id`, `user_id`, `recipe_id`, `created_at`) VALUES
(4, 1, 4, '2026-06-07 20:51:21'),
(6, 1, 25, '2026-06-08 13:36:13');

-- --------------------------------------------------------

--
-- Table structure for table `ingredients`
--

CREATE TABLE `ingredients` (
  `id` int(11) NOT NULL,
  `recipe_id` int(11) NOT NULL,
  `name` varchar(255) NOT NULL,
  `amount` varchar(100) DEFAULT NULL,
  `unit` varchar(50) DEFAULT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data for table `ingredients`
--

INSERT INTO `ingredients` (`id`, `recipe_id`, `name`, `amount`, `unit`) VALUES
(3, 4, 'jambu', '1', 'pcs'),
(5, 1, 'Ayam', '1', 'ekor'),
(6, 1, 'Tepung terigu', '100', 'gram'),
(7, 1, 'Bawang putih', '5', 'siung'),
(8, 2, 'Nasi', '2', 'piring'),
(9, 2, 'Telur', '2', 'butir'),
(10, 2, 'Kecap manis', '2', 'sdm'),
(11, 1, 'Ayam potong', '1', 'ekor'),
(12, 1, 'Bawang putih', '5', 'siung'),
(13, 1, 'Kemiri', '4', 'butir'),
(14, 1, 'Ketumbar', '1', 'sdt'),
(15, 1, 'Kunyit', '2', 'cm'),
(16, 1, 'Serai', '2', 'batang'),
(17, 1, 'Daun salam', '3', 'lembar'),
(18, 1, 'Lengkuas geprek', '3', 'cm'),
(19, 1, 'Garam', '1.5', 'sdt'),
(20, 1, 'Air untuk ungkep', '500', 'ml'),
(21, 1, 'Minyak goreng', '500', 'ml'),
(22, 1, 'Tepung beras (untuk kremes)', '100', 'g'),
(23, 1, 'Tepung tapioka (untuk kremes)', '50', 'g'),
(24, 1, 'Bawang putih halus (untuk kremes)', '3', 'siung'),
(25, 1, 'Garam (untuk kremes)', '0.5', 'sdt'),
(26, 1, 'Kaldu sisa ungkep', '150', 'ml'),
(27, 2, 'Nasi putih dingin', '2', 'porsi'),
(28, 2, 'Telur', '2', ''),
(29, 2, 'Udang kupas', '100', 'g'),
(30, 2, 'Daging ayam fillet iris tipis', '100', 'g'),
(31, 2, 'Bawang putih', '4', 'siung'),
(32, 2, 'Bawang merah', '5', 'siung'),
(33, 2, 'Cabai merah iris', '2', 'buah'),
(34, 2, 'Kecap manis', '3', 'sdm'),
(35, 2, 'Saus tiram', '1', 'sdm'),
(36, 2, 'Garam', '1', 'sdt'),
(37, 2, 'Merica bubuk', '0.5', 'sdt'),
(38, 2, 'Minyak goreng', '4', 'sdm'),
(39, 2, 'Daun bawang iris', '2', 'batang'),
(40, 2, 'Bawang goreng untuk taburan', '2', 'sdm'),
(41, 4, 'Jambu biji merah', '3', 'buah'),
(42, 4, 'Gula pasir', '2', 'sdm'),
(43, 4, 'Air matang', '200', 'ml'),
(44, 4, 'Es batu', '5', 'butir'),
(45, 4, 'Susu kental manis', '1', 'sdm'),
(46, 5, 'Ayam kampung', '500', 'g'),
(47, 5, 'Air', '1.5', 'liter'),
(48, 5, 'Serai', '2', 'batang'),
(49, 5, 'Daun salam', '3', 'lembar'),
(50, 5, 'Daun jeruk', '4', 'lembar'),
(51, 5, 'Bawang putih', '5', 'siung'),
(52, 5, 'Bawang merah', '6', 'siung'),
(53, 5, 'Kunyit', '2', 'cm'),
(54, 5, 'Jahe', '2', 'cm'),
(55, 5, 'Kemiri', '4', 'butir'),
(56, 5, 'Garam', '1.5', 'sdt'),
(57, 5, 'Merica', '1', 'sdt'),
(58, 5, 'Minyak goreng', '3', 'sdm'),
(59, 5, 'Tauge', '100', 'g'),
(60, 5, 'Soun / bihun', '50', 'g'),
(61, 5, 'Telur rebus', '4', ''),
(62, 5, 'Daun bawang iris', '2', 'batang'),
(63, 6, 'Daging sapi sengkel', '1', 'kg'),
(64, 6, 'Santan kental', '800', 'ml'),
(65, 6, 'Serai', '3', 'batang'),
(66, 6, 'Daun salam', '4', 'lembar'),
(67, 6, 'Daun jeruk', '6', 'lembar'),
(68, 6, 'Lengkuas', '3', 'cm'),
(69, 6, 'Bawang merah', '12', 'siung'),
(70, 6, 'Bawang putih', '6', 'siung'),
(71, 6, 'Cabai merah keriting', '15', 'buah'),
(72, 6, 'Cabai merah besar', '5', 'buah'),
(73, 6, 'Kunyit', '2', 'cm'),
(74, 6, 'Jahe', '3', 'cm'),
(75, 6, 'Kemiri', '6', 'butir'),
(76, 6, 'Garam', '2', 'sdt'),
(77, 6, 'Gula merah', '1', 'sdm'),
(78, 7, 'Tahu goreng', '4', 'potong'),
(79, 7, 'Tempe goreng', '4', 'potong'),
(80, 7, 'Telur rebus', '3', ''),
(81, 7, 'Kentang rebus', '2', 'buah'),
(82, 7, 'Tauge', '100', 'g'),
(83, 7, 'Kacang panjang', '100', 'g'),
(84, 7, 'Bayam', '100', 'g'),
(85, 7, 'Timun', '1', 'buah'),
(86, 7, 'Kacang tanah goreng', '200', 'g'),
(87, 7, 'Cabai merah', '3', 'buah'),
(88, 7, 'Bawang putih', '2', 'siung'),
(89, 7, 'Kecap manis', '2', 'sdm'),
(90, 7, 'Gula merah', '1', 'sdm'),
(91, 7, 'Garam', '1', 'sdt'),
(92, 7, 'Air jeruk nipis', '1', 'sdm'),
(93, 7, 'Air matang', '100', 'ml'),
(94, 8, 'Tepung terigu', '200', 'g'),
(95, 8, 'Ragi instan', '1', 'sdt'),
(96, 8, 'Baking powder', '1', 'sdt'),
(97, 8, 'Gula pasir', '50', 'g'),
(98, 8, 'Telur', '2', ''),
(99, 8, 'Susu cair', '250', 'ml'),
(100, 8, 'Garam', '0.5', 'sdt'),
(101, 8, 'Mentega untuk olesan', '50', 'g'),
(102, 8, 'Keju parut', '100', 'g'),
(103, 8, 'Coklat meses', '50', 'g'),
(104, 8, 'Susu kental manis', '3', 'sdm'),
(105, 9, 'Teh celup', '2', 'kantong'),
(106, 9, 'Air mendidih', '200', 'ml'),
(107, 9, 'Gula pasir', '3', 'sdm'),
(108, 9, 'Es batu', '1', 'gelas'),
(109, 9, 'Air dingin', '200', 'ml'),
(110, 10, 'Beras', '150', 'g'),
(111, 10, 'Ayam fillet', '200', 'g'),
(112, 10, 'Kaldu ayam', '1', 'liter'),
(113, 10, 'Jahe', '2', 'cm'),
(114, 10, 'Bawang putih', '3', 'siung'),
(115, 10, 'Garam', '1', 'sdt'),
(116, 10, 'Merica', '0.5', 'sdt'),
(117, 10, 'Kecap asin', '1', 'sdm'),
(118, 10, 'Daun bawang iris', '2', 'batang'),
(119, 10, 'Bawang goreng', '2', 'sdm'),
(120, 10, 'Seledri', '2', 'batang'),
(121, 13, 'Ayam potong', '1', 'ekor'),
(122, 13, 'Santan kental', '400', 'ml'),
(123, 13, 'Santan encer', '600', 'ml'),
(124, 13, 'Serai', '2', 'batang'),
(125, 13, 'Daun salam', '3', 'lembar'),
(126, 13, 'Daun jeruk', '4', 'lembar'),
(127, 13, 'Bawang merah', '8', 'siung'),
(128, 13, 'Bawang putih', '5', 'siung'),
(129, 13, 'Kemiri', '5', 'butir'),
(130, 13, 'Ketumbar', '1', 'sdt'),
(131, 13, 'Kunyit', '1.5', 'cm'),
(132, 13, 'Jahe', '2', 'cm'),
(133, 13, 'Lengkuas', '2', 'cm'),
(134, 13, 'Garam', '1.5', 'sdt'),
(135, 13, 'Gula pasir', '0.5', 'sdt'),
(136, 13, 'Minyak goreng', '3', 'sdm'),
(137, 14, 'Mie telur kering', '150', 'g'),
(138, 14, 'Telur', '2', ''),
(139, 14, 'Udang', '100', 'g'),
(140, 14, 'Bakso sapi', '6', 'butir'),
(141, 14, 'Kol iris', '100', 'g'),
(142, 14, 'Wortel iris', '1', 'buah'),
(143, 14, 'Daun bawang', '2', 'batang'),
(144, 14, 'Bawang putih', '4', 'siung'),
(145, 14, 'Bawang merah', '4', 'siung'),
(146, 14, 'Kecap manis', '3', 'sdm'),
(147, 14, 'Saus tiram', '1', 'sdm'),
(148, 14, 'Minyak wijen', '1', 'sdt'),
(149, 14, 'Garam', '1', 'sdt'),
(150, 14, 'Merica', '0.5', 'sdt'),
(151, 14, 'Minyak goreng', '4', 'sdm'),
(152, 15, 'Tepung ketan', '200', 'g'),
(153, 15, 'Air pandan (dari daun pandan + air)', '150', 'ml'),
(154, 15, 'Gula merah serut', '100', 'g'),
(155, 15, 'Garam', '0.25', 'sdt'),
(156, 15, 'Kelapa parut muda', '150', 'g'),
(157, 15, 'Garam untuk kelapa', '0.5', 'sdt'),
(158, 16, 'Ayam potong', '1', 'ekor'),
(159, 16, 'Kecap manis', '5', 'sdm'),
(160, 16, 'Bawang putih', '5', 'siung'),
(161, 16, 'Bawang merah', '6', 'siung'),
(162, 16, 'Kemiri', '4', 'butir'),
(163, 16, 'Ketumbar', '1', 'sdt'),
(164, 16, 'Kunyit', '1', 'cm'),
(165, 16, 'Jahe', '2', 'cm'),
(166, 16, 'Serai', '2', 'batang'),
(167, 16, 'Garam', '1.5', 'sdt'),
(168, 16, 'Gula merah', '1', 'sdm'),
(169, 16, 'Minyak goreng', '3', 'sdm'),
(170, 16, 'Air jeruk nipis', '2', 'sdm'),
(171, 17, 'Labu siam', '200', 'g'),
(172, 17, 'Kacang panjang', '100', 'g'),
(173, 17, 'Terong ungu', '1', 'buah'),
(174, 17, 'Tempe', '100', 'g'),
(175, 17, 'Tahu', '2', 'potong'),
(176, 17, 'Santan', '600', 'ml'),
(177, 17, 'Daun salam', '2', 'lembar'),
(178, 17, 'Serai', '1', 'batang'),
(179, 17, 'Lengkuas', '2', 'cm'),
(180, 17, 'Bawang merah', '5', 'siung'),
(181, 17, 'Bawang putih', '3', 'siung'),
(182, 17, 'Cabai merah', '3', 'buah'),
(183, 17, 'Garam', '1.5', 'sdt'),
(184, 17, 'Gula pasir', '0.5', 'sdt'),
(185, 18, 'Tepung terigu', '150', 'g'),
(186, 18, 'Pisang matang', '3', 'buah'),
(187, 18, 'Telur', '2', ''),
(188, 18, 'Susu cair', '150', 'ml'),
(189, 18, 'Gula pasir', '2', 'sdm'),
(190, 18, 'Baking powder', '1', 'sdt'),
(191, 18, 'Garam', '0.25', 'sdt'),
(192, 18, 'Mentega cair', '2', 'sdm'),
(193, 18, 'Madu untuk topping', '2', 'sdm'),
(194, 19, 'Alpukat matang', '2', 'buah'),
(195, 19, 'Susu kental manis', '3', 'sdm'),
(196, 19, 'Susu cair', '100', 'ml'),
(197, 19, 'Es batu', '1', 'gelas'),
(198, 19, 'Gula pasir', '1', 'sdm'),
(199, 19, 'Air matang', '50', 'ml'),
(200, 21, 'Daging sapi has dalam', '300', 'g'),
(201, 21, 'Tomat merah', '4', 'buah'),
(202, 21, 'Wortel', '2', 'buah'),
(203, 21, 'Kentang', '2', 'buah'),
(204, 21, 'Bawang bombay', '1', 'buah'),
(205, 21, 'Bawang putih', '4', 'siung'),
(206, 21, 'Seledri', '2', 'batang'),
(207, 21, 'Daun bawang', '2', 'batang'),
(208, 21, 'Kaldu sapi', '1', 'liter'),
(209, 21, 'Garam', '1.5', 'sdt'),
(210, 21, 'Merica', '1', 'sdt'),
(211, 21, 'Gula pasir', '0.5', 'sdt'),
(212, 21, 'Minyak goreng', '2', 'sdm'),
(213, 23, 'Beras', '400', 'g'),
(214, 23, 'Santan', '600', 'ml'),
(215, 23, 'Serai', '2', 'batang'),
(216, 23, 'Daun salam', '3', 'lembar'),
(217, 23, 'Daun pandan', '2', 'lembar'),
(218, 23, 'Garam', '1.5', 'sdt'),
(219, 23, 'Bawang goreng untuk taburan', '3', 'sdm'),
(220, 25, 'Tepung beras', '100', 'g'),
(221, 25, 'Tepung sagu', '50', 'g'),
(222, 25, 'Air daun pandan', '400', 'ml'),
(223, 25, 'Garam', '0.25', 'sdt'),
(224, 25, 'Santan kental', '300', 'ml'),
(225, 25, 'Gula merah cair', '150', 'ml'),
(226, 25, 'Es batu serut', '2', 'gelas'),
(227, 25, 'Gula pasir', '2', 'sdm');

-- --------------------------------------------------------

--
-- Table structure for table `ratings`
--

CREATE TABLE `ratings` (
  `id` int(11) NOT NULL,
  `user_id` int(11) NOT NULL,
  `recipe_id` int(11) NOT NULL,
  `rating` int(11) NOT NULL CHECK (`rating` between 1 and 5),
  `created_at` datetime DEFAULT current_timestamp()
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

-- --------------------------------------------------------

--
-- Table structure for table `recipes`
--

CREATE TABLE `recipes` (
  `id` int(11) NOT NULL,
  `user_id` int(11) NOT NULL,
  `category_id` int(11) NOT NULL,
  `title` varchar(255) NOT NULL,
  `cooking_time` int(11) DEFAULT NULL COMMENT 'in minutes',
  `portion` int(11) DEFAULT NULL,
  `calorie` int(11) DEFAULT NULL,
  `difficulty` varchar(50) DEFAULT NULL COMMENT 'easy / medium / hard',
  `created_at` datetime DEFAULT current_timestamp(),
  `updated_at` datetime DEFAULT current_timestamp() ON UPDATE current_timestamp()
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data for table `recipes`
--

INSERT INTO `recipes` (`id`, `user_id`, `category_id`, `title`, `cooking_time`, `portion`, `calorie`, `difficulty`, `created_at`, `updated_at`) VALUES
(1, 1, 1, 'Ayam Goreng Kremes', 45, 4, 350, 'medium', '2026-06-07 20:17:04', '2026-06-07 20:17:04'),
(2, 2, 2, 'Nasi Goreng Spesial', 20, 2, 420, 'easy', '2026-06-07 20:18:49', '2026-06-07 20:18:49'),
(4, 1, 4, 'jus jambu', 10, 1, 30, 'easy', '2026-06-07 20:37:34', '2026-06-07 20:37:34'),
(5, 1, 1, 'Soto Ayam', 60, 4, 280, 'medium', '2026-06-08 13:19:25', '2026-06-08 13:19:25'),
(6, 2, 1, 'Rendang Daging', 180, 6, 450, 'hard', '2026-06-08 13:19:59', '2026-06-08 13:19:59'),
(7, 1, 1, 'Gado-Gado', 30, 3, 320, 'easy', '2026-06-08 13:20:15', '2026-06-08 13:20:15'),
(8, 2, 3, 'Martabak Manis', 40, 8, 380, 'medium', '2026-06-08 13:20:28', '2026-06-08 13:20:28'),
(9, 1, 4, 'Es Teh Manis', 10, 2, 80, 'easy', '2026-06-08 13:20:46', '2026-06-08 13:20:46'),
(10, 2, 2, 'Bubur Ayam', 45, 4, 250, 'medium', '2026-06-08 13:21:06', '2026-06-08 13:21:06'),
(13, 2, 1, 'Opor Ayam', 60, 5, 350, 'medium', '2026-06-08 13:21:50', '2026-06-08 13:21:50'),
(14, 1, 1, 'Mie Goreng Spesial', 25, 2, 400, 'easy', '2026-06-08 13:22:06', '2026-06-08 13:22:06'),
(15, 2, 3, 'Klepon', 35, 20, 120, 'medium', '2026-06-08 13:22:22', '2026-06-08 13:22:22'),
(16, 1, 1, 'Ayam Bakar Kecap', 60, 4, 320, 'medium', '2026-06-08 13:23:50', '2026-06-08 13:23:50'),
(17, 2, 1, 'Sayur Lodeh', 40, 5, 180, 'easy', '2026-06-08 13:24:03', '2026-06-08 13:24:03'),
(18, 1, 2, 'Pancake Pisang', 20, 3, 290, 'easy', '2026-06-08 13:24:21', '2026-06-08 13:24:21'),
(19, 2, 4, 'Jus Alpukat', 10, 2, 220, 'easy', '2026-06-08 13:25:03', '2026-06-08 13:25:03'),
(21, 2, 1, 'Sup Tomat Daging', 50, 4, 300, 'medium', '2026-06-08 13:25:28', '2026-06-08 13:25:28'),
(23, 2, 2, 'Nasi Uduk', 40, 4, 350, 'medium', '2026-06-08 13:26:05', '2026-06-08 13:26:05'),
(25, 2, 4, 'Es Dawet', 30, 4, 190, 'medium', '2026-06-08 13:26:37', '2026-06-08 13:26:37');

-- --------------------------------------------------------

--
-- Table structure for table `social_media`
--

CREATE TABLE `social_media` (
  `id` int(11) NOT NULL,
  `user_id` int(11) NOT NULL,
  `platform` varchar(100) NOT NULL,
  `name` varchar(255) DEFAULT NULL,
  `url` varchar(500) DEFAULT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

-- --------------------------------------------------------

--
-- Table structure for table `steps`
--

CREATE TABLE `steps` (
  `id` int(11) NOT NULL,
  `recipe_id` int(11) NOT NULL,
  `step_number` int(11) NOT NULL,
  `description` text NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data for table `steps`
--

INSERT INTO `steps` (`id`, `recipe_id`, `step_number`, `description`) VALUES
(3, 4, 1, 'blender jambu'),
(4, 1, 1, 'Cuci bersih ayam dan potong sesuai selera.'),
(5, 1, 2, 'Marinasi ayam dengan bumbu selama 30 menit.'),
(6, 1, 3, 'Goreng ayam hingga kecoklatan dan matang.'),
(7, 2, 1, 'Panaskan minyak dan orak-arik telur.'),
(8, 2, 2, 'Masukkan nasi dan aduk rata bersama bumbu.'),
(9, 2, 3, 'Tambahkan kecap manis, aduk hingga merata dan sajikan.'),
(10, 2, 1, 'Haluskan bawang merah dan bawang putih. Iris tipis cabai merah, sisihkan.'),
(11, 2, 2, 'Panaskan minyak, tumis bumbu halus dan cabai hingga harum dan matang.'),
(12, 2, 3, 'Masukkan ayam iris, tumis hingga berubah warna. Tambahkan udang, masak hingga matang.'),
(13, 2, 4, 'Geser semua bahan ke pinggir wajan, masukkan telur dan orak-arik hingga setengah matang.'),
(14, 2, 5, 'Masukkan nasi putih, aduk rata dengan semua bahan. Tambahkan kecap manis, saus tiram, garam, dan merica.'),
(15, 2, 6, 'Aduk terus dengan api besar hingga nasi tercampur rata dan sedikit kering. Koreksi rasa.'),
(16, 2, 7, 'Angkat, taburi daun bawang dan bawang goreng. Sajikan dengan kerupuk dan acar.'),
(17, 4, 1, 'Cuci bersih jambu biji, kupas dan potong-potong kasar, buang bijinya.'),
(18, 4, 2, 'Masukkan jambu, gula pasir, dan air matang ke dalam blender.'),
(19, 4, 3, 'Blender hingga halus. Saring menggunakan saringan halus jika tidak suka ampas.'),
(20, 4, 4, 'Tuang ke gelas berisi es batu, tambahkan susu kental manis. Aduk dan sajikan.'),
(21, 5, 1, 'Rebus ayam dengan air, serai, daun salam, dan daun jeruk. Masak hingga ayam empuk, angkat dan suwir-suwir.'),
(22, 5, 2, 'Haluskan bawang merah, bawang putih, kunyit, jahe, dan kemiri menjadi bumbu halus.'),
(23, 5, 3, 'Tumis bumbu halus dengan minyak hingga harum dan matang, masukkan ke kaldu ayam.'),
(24, 5, 4, 'Masak kaldu dengan bumbu hingga mendidih. Tambahkan garam dan merica. Koreksi rasa.'),
(25, 5, 5, 'Rendam soun/bihun dengan air panas hingga lunak, tiriskan. Rebus tauge sebentar.'),
(26, 5, 6, 'Tata soun, tauge, suwiran ayam, dan telur rebus dalam mangkuk. Siram dengan kuah panas.'),
(27, 5, 7, 'Taburi daun bawang iris dan bawang goreng. Sajikan dengan perkedel dan sambal.'),
(28, 6, 1, 'Haluskan bawang merah, bawang putih, cabai, kemiri, kunyit, dan jahe menjadi bumbu halus.'),
(29, 6, 2, 'Tumis bumbu halus bersama serai yang digeprek, lengkuas, daun salam, dan daun jeruk hingga harum.'),
(30, 6, 3, 'Masukkan potongan daging sapi, aduk hingga berubah warna.'),
(31, 6, 4, 'Tuang santan kental, masak dengan api sedang sambil terus diaduk agar santan tidak pecah.'),
(32, 6, 5, 'Tambahkan garam dan gula merah. Terus masak dengan api kecil selama ±2,5 jam hingga santan menyusut.'),
(33, 6, 6, 'Aduk sesekali. Masak hingga santan benar-benar kering dan daging berwarna cokelat kehitaman.'),
(34, 6, 7, 'Koreksi rasa. Angkat dan sajikan dengan nasi putih hangat.'),
(35, 7, 1, 'Rebus kacang panjang, bayam, dan tauge masing-masing sebentar. Tiriskan dan sisihkan.'),
(36, 7, 2, 'Goreng tahu dan tempe hingga kecokelatan. Rebus kentang hingga empuk, kupas dan potong.'),
(37, 7, 3, 'Buat saus kacang: haluskan kacang tanah goreng, cabai, dan bawang putih.'),
(38, 7, 4, 'Masak saus kacang dengan air, kecap manis, gula merah, garam, dan air jeruk nipis hingga mengental.'),
(39, 7, 5, 'Tata semua sayuran, tahu, tempe, dan telur di piring. Siram dengan saus kacang.'),
(40, 7, 6, 'Sajikan dengan kerupuk dan emping sebagai pelengkap.'),
(41, 8, 1, 'Campurkan tepung terigu, ragi, baking powder, dan gula. Tambahkan telur dan susu cair, aduk hingga rata dan tidak bergerindil.'),
(42, 8, 2, 'Tambahkan garam, aduk rata. Diamkan adonan 30 menit hingga berbuih.'),
(43, 8, 3, 'Panaskan cetakan martabak atau teflon tebal dengan api kecil, olesi sedikit minyak.'),
(44, 8, 4, 'Tuang adonan, tutup dan masak hingga permukaan berlubang-lubang dan matang.'),
(45, 8, 5, 'Angkat, olesi dengan mentega saat masih panas.'),
(46, 8, 6, 'Taburi keju parut, meses, dan tuang susu kental manis. Lipat dua dan potong-potong.'),
(47, 8, 7, 'Sajikan hangat.'),
(48, 9, 1, 'Seduh teh celup dengan air mendidih selama 3-5 menit. Angkat kantong teh.'),
(49, 9, 2, 'Larutkan gula pasir ke dalam teh panas, aduk hingga gula larut.'),
(50, 9, 3, 'Biarkan teh sedikit dingin, lalu tuang ke gelas berisi es batu.'),
(51, 9, 4, 'Tambahkan air dingin jika ingin lebih encer. Sajikan segera.'),
(52, 10, 1, 'Rebus beras dengan kaldu ayam dan jahe geprek. Masak dengan api kecil sambil sesekali diaduk hingga menjadi bubur.'),
(53, 10, 2, 'Rebus ayam fillet dalam kaldu terpisah, suwir-suwir, bumbui dengan garam dan merica.'),
(54, 10, 3, 'Haluskan bawang putih, tumis hingga harum, masukkan ke dalam bubur.'),
(55, 10, 4, 'Tambahkan garam, merica, dan kecap asin ke bubur. Koreksi rasa.'),
(56, 10, 5, 'Tuang bubur ke mangkuk, beri topping suwiran ayam, daun bawang, seledri, dan bawang goreng.'),
(57, 10, 6, 'Sajikan dengan kerupuk dan sambal.'),
(58, 13, 1, 'Haluskan bawang merah, bawang putih, kemiri, ketumbar, kunyit, dan jahe.'),
(59, 13, 2, 'Tumis bumbu halus dengan minyak hingga harum, masukkan serai, lengkuas, daun salam, dan daun jeruk.'),
(60, 13, 3, 'Masukkan potongan ayam, aduk hingga ayam berubah warna.'),
(61, 13, 4, 'Tuang santan encer, masak dengan api sedang hingga ayam setengah matang.'),
(62, 13, 5, 'Tambahkan santan kental, garam, dan gula. Masak dengan api kecil sambil sesekali diaduk.'),
(63, 13, 6, 'Masak hingga kuah mengental dan ayam benar-benar matang dan bumbu meresap.'),
(64, 13, 7, 'Koreksi rasa. Sajikan dengan nasi putih dan pelengkap lainnya.'),
(65, 14, 1, 'Rebus mie telur sesuai petunjuk kemasan hingga matang al dente. Tiriskan dan beri sedikit minyak agar tidak lengket.'),
(66, 14, 2, 'Haluskan bawang merah dan bawang putih. Tumis dengan minyak panas hingga harum.'),
(67, 14, 3, 'Masukkan udang dan bakso, tumis hingga udang berubah warna.'),
(68, 14, 4, 'Sisihkan bahan ke pinggir wajan, goreng telur orak-arik.'),
(69, 14, 5, 'Masukkan wortel dan kol, tumis sebentar. Tambahkan mie, kecap manis, saus tiram, garam, dan merica.'),
(70, 14, 6, 'Aduk rata semua bahan hingga tercampur sempurna. Tambahkan daun bawang dan minyak wijen.'),
(71, 14, 7, 'Koreksi rasa. Sajikan panas dengan acar dan kerupuk.'),
(72, 15, 1, 'Campur tepung ketan dengan garam. Tambahkan air pandan sedikit demi sedikit sambil diuleni hingga adonan bisa dibentuk.'),
(73, 15, 2, 'Ambil sejumput adonan, pipihkan, isi dengan gula merah serut secukupnya.'),
(74, 15, 3, 'Bulatkan dan pastikan gula merah tertutup rapat agar tidak bocor saat direbus.'),
(75, 15, 4, 'Rebus klepon dalam air mendidih hingga mengapung (±5 menit). Angkat dan tiriskan.'),
(76, 15, 5, 'Campur kelapa parut dengan garam, kukus 5 menit. Gulingkan klepon ke kelapa parut.'),
(77, 15, 6, 'Sajikan dalam wadah atau pincuk daun pisang.'),
(78, 16, 1, 'Haluskan bawang merah, bawang putih, kemiri, ketumbar, kunyit, dan jahe.'),
(79, 16, 2, 'Lumuri ayam dengan bumbu halus, kecap manis, garam, gula merah, air jeruk nipis. Diamkan 1 jam agar bumbu meresap.'),
(80, 16, 3, 'Ungkep ayam berbumbu dengan api kecil dan sedikit air selama 30 menit hingga bumbu meresap sempurna.'),
(81, 16, 4, 'Panaskan bara api atau grill. Bakar ayam sambil dioles sisa bumbu ungkepan.'),
(82, 16, 5, 'Bakar kedua sisi hingga matang dan sedikit gosong di bagian tepinya.'),
(83, 16, 6, 'Sajikan dengan nasi putih, lalapan, dan sambal.'),
(84, 17, 1, 'Haluskan bawang merah, bawang putih, dan cabai merah.'),
(85, 17, 2, 'Tumis bumbu halus dengan minyak hingga harum, masukkan serai, lengkuas, dan daun salam.'),
(86, 17, 3, 'Tuang santan, aduk rata, masak dengan api sedang sambil terus diaduk.'),
(87, 17, 4, 'Masukkan labu siam dan wortel, masak 5 menit.'),
(88, 17, 5, 'Tambahkan kacang panjang, terong, tempe, dan tahu. Masak hingga semua sayur matang.'),
(89, 17, 6, 'Tambahkan garam dan gula. Koreksi rasa. Sajikan dengan nasi putih.'),
(90, 18, 1, 'Haluskan pisang matang dengan garpu hingga menjadi pure.'),
(91, 18, 2, 'Campurkan tepung terigu, baking powder, gula, dan garam dalam wadah. Buat lubang di tengah.'),
(92, 18, 3, 'Masukkan telur, susu cair, pure pisang, dan mentega cair ke dalam lubang. Aduk hingga rata, jangan terlalu berlebihan mengaduk.'),
(93, 18, 4, 'Panaskan teflon anti lengket dengan api kecil, olesi sedikit mentega.'),
(94, 18, 5, 'Tuang 3-4 sdm adonan. Masak hingga muncul gelembung di permukaan dan pinggiran matang.'),
(95, 18, 6, 'Balik dan masak sisi lainnya ±1 menit. Lakukan hingga adonan habis.'),
(96, 18, 7, 'Sajikan pancake bertumpuk dengan topping madu atau selai sesuai selera.'),
(97, 19, 1, 'Belah alpukat, ambil dagingnya dengan sendok. Pastikan alpukat sudah matang sempurna.'),
(98, 19, 2, 'Masukkan daging alpukat, susu kental manis, susu cair, gula, dan air ke dalam blender.'),
(99, 19, 3, 'Blender hingga halus dan creamy.'),
(100, 19, 4, 'Tuang ke gelas berisi es batu. Beri tambahan susu kental manis di atasnya jika suka.'),
(101, 19, 5, 'Sajikan segera selagi dingin.'),
(102, 21, 1, 'Potong daging sapi dadu 3 cm. Rebus sebentar, buang air rebusan pertama untuk menghilangkan kotoran.'),
(103, 21, 2, 'Iris bawang bombay dan tumis dengan bawang putih cincang hingga harum.'),
(104, 21, 3, 'Masukkan daging, tuang kaldu sapi. Rebus dengan api sedang 30 menit.'),
(105, 21, 4, 'Masukkan wortel dan kentang yang sudah dipotong dadu. Masak 10 menit.'),
(106, 21, 5, 'Tambahkan tomat yang sudah dipotong-potong. Masak hingga tomat hancur dan menyatu dengan kuah.'),
(107, 21, 6, 'Bumbui dengan garam, merica, dan gula. Koreksi rasa.'),
(108, 21, 7, 'Taburi daun bawang dan seledri iris. Sajikan panas.'),
(109, 23, 1, 'Cuci beras hingga bersih, tiriskan.'),
(110, 23, 2, 'Masak beras dengan santan, serai geprek, daun salam, daun pandan, dan garam dalam rice cooker atau panci.'),
(111, 23, 3, 'Jika menggunakan panci, masak dengan api sedang sambil sesekali diaduk agar santan tidak gosong di dasar.'),
(112, 23, 4, 'Setelah santan terserap, kecilkan api, tutup panci, dan kukus 20 menit hingga nasi matang.'),
(113, 23, 5, 'Angkat daun salam, serai, dan daun pandan. Aduk nasi agar pulen.'),
(114, 23, 6, 'Sajikan nasi uduk dengan bawang goreng, ayam goreng, tempe orek, dan sambal.'),
(115, 25, 1, 'Campur tepung beras, tepung sagu, garam, dan air daun pandan. Aduk rata hingga tidak bergerindil.'),
(116, 25, 2, 'Masak adonan dengan api sedang sambil terus diaduk hingga mengental dan matang (tidak lengket di panci).'),
(117, 25, 3, 'Cetak adonan panas melalui cetakan dawet atau saringan berlubang langsung ke dalam air dingin berisi es. Dawet akan langsung membeku berbentuk panjang.'),
(118, 25, 4, 'Buat santan cair dengan sedikit garam, panaskan sebentar lalu dinginkan.'),
(119, 25, 5, 'Cairkan gula merah dengan sedikit air, saring, panaskan hingga larut sempurna. Dinginkan.'),
(120, 25, 6, 'Tata dawet dalam gelas, tambahkan es batu serut, siram dengan santan dan gula merah cair.'),
(121, 25, 7, 'Tambahkan gula pasir jika kurang manis. Sajikan segera.');

-- --------------------------------------------------------

--
-- Table structure for table `users`
--

CREATE TABLE `users` (
  `id` int(11) NOT NULL,
  `name` varchar(255) NOT NULL,
  `username` varchar(255) NOT NULL,
  `bio` text DEFAULT NULL,
  `phone` varchar(20) DEFAULT NULL,
  `email` varchar(255) NOT NULL,
  `password` varchar(255) NOT NULL,
  `created_at` datetime DEFAULT current_timestamp()
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data for table `users`
--

INSERT INTO `users` (`id`, `name`, `username`, `bio`, `phone`, `email`, `password`, `created_at`) VALUES
(1, 'Budi Santoso', 'budisantoso', 'Food enthusiast dari Surabaya', '081234567890', 'budi@email.com', '8d969eef6ecad3c29a3a629280e686cf0c3f5d5a86aff3ca12020c923adc6c92', '2026-06-07 19:48:21'),
(2, 'Siti Rahayu', 'sitirahayu', 'Home cook berbagi resep sehari-hari', '089876543210', 'siti@email.com', '8d969eef6ecad3c29a3a629280e686cf0c3f5d5a86aff3ca12020c923adc6c92', '2026-06-07 19:48:21'),
(3, 'annisaeva', 'annisa', '', '', 'annisa@email.com', '8d969eef6ecad3c29a3a629280e686cf0c3f5d5a86aff3ca12020c923adc6c92', '2026-06-10 16:50:16');

-- --------------------------------------------------------

--
-- Table structure for table `user_recipes`
--

CREATE TABLE `user_recipes` (
  `id` int(11) NOT NULL,
  `user_id` int(11) NOT NULL,
  `recipe_id` int(11) NOT NULL,
  `created_at` datetime DEFAULT current_timestamp()
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Indexes for dumped tables
--

--
-- Indexes for table `categories`
--
ALTER TABLE `categories`
  ADD PRIMARY KEY (`id`);

--
-- Indexes for table `comments`
--
ALTER TABLE `comments`
  ADD PRIMARY KEY (`id`),
  ADD KEY `fk_comment_user` (`user_id`),
  ADD KEY `fk_comment_recipe` (`recipe_id`);

--
-- Indexes for table `favorites`
--
ALTER TABLE `favorites`
  ADD PRIMARY KEY (`id`),
  ADD UNIQUE KEY `uq_favorite` (`user_id`,`recipe_id`),
  ADD KEY `fk_favorite_recipe` (`recipe_id`);

--
-- Indexes for table `ingredients`
--
ALTER TABLE `ingredients`
  ADD PRIMARY KEY (`id`),
  ADD KEY `fk_ingredient_recipe` (`recipe_id`);

--
-- Indexes for table `ratings`
--
ALTER TABLE `ratings`
  ADD PRIMARY KEY (`id`),
  ADD UNIQUE KEY `uq_rating` (`user_id`,`recipe_id`),
  ADD KEY `fk_rating_recipe` (`recipe_id`);

--
-- Indexes for table `recipes`
--
ALTER TABLE `recipes`
  ADD PRIMARY KEY (`id`),
  ADD KEY `fk_recipe_user` (`user_id`),
  ADD KEY `fk_recipe_category` (`category_id`);

--
-- Indexes for table `social_media`
--
ALTER TABLE `social_media`
  ADD PRIMARY KEY (`id`),
  ADD KEY `fk_socialmedia_user` (`user_id`);

--
-- Indexes for table `steps`
--
ALTER TABLE `steps`
  ADD PRIMARY KEY (`id`),
  ADD KEY `fk_step_recipe` (`recipe_id`);

--
-- Indexes for table `users`
--
ALTER TABLE `users`
  ADD PRIMARY KEY (`id`),
  ADD UNIQUE KEY `username` (`username`),
  ADD UNIQUE KEY `email` (`email`);

--
-- Indexes for table `user_recipes`
--
ALTER TABLE `user_recipes`
  ADD PRIMARY KEY (`id`),
  ADD UNIQUE KEY `uq_user_recipe` (`user_id`,`recipe_id`),
  ADD KEY `fk_userrecipe_recipe` (`recipe_id`);

--
-- AUTO_INCREMENT for dumped tables
--

--
-- AUTO_INCREMENT for table `categories`
--
ALTER TABLE `categories`
  MODIFY `id` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=5;

--
-- AUTO_INCREMENT for table `comments`
--
ALTER TABLE `comments`
  MODIFY `id` int(11) NOT NULL AUTO_INCREMENT;

--
-- AUTO_INCREMENT for table `favorites`
--
ALTER TABLE `favorites`
  MODIFY `id` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=7;

--
-- AUTO_INCREMENT for table `ingredients`
--
ALTER TABLE `ingredients`
  MODIFY `id` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=228;

--
-- AUTO_INCREMENT for table `ratings`
--
ALTER TABLE `ratings`
  MODIFY `id` int(11) NOT NULL AUTO_INCREMENT;

--
-- AUTO_INCREMENT for table `recipes`
--
ALTER TABLE `recipes`
  MODIFY `id` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=26;

--
-- AUTO_INCREMENT for table `social_media`
--
ALTER TABLE `social_media`
  MODIFY `id` int(11) NOT NULL AUTO_INCREMENT;

--
-- AUTO_INCREMENT for table `steps`
--
ALTER TABLE `steps`
  MODIFY `id` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=122;

--
-- AUTO_INCREMENT for table `users`
--
ALTER TABLE `users`
  MODIFY `id` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=4;

--
-- AUTO_INCREMENT for table `user_recipes`
--
ALTER TABLE `user_recipes`
  MODIFY `id` int(11) NOT NULL AUTO_INCREMENT;

--
-- Constraints for dumped tables
--

--
-- Constraints for table `comments`
--
ALTER TABLE `comments`
  ADD CONSTRAINT `fk_comment_recipe` FOREIGN KEY (`recipe_id`) REFERENCES `recipes` (`id`) ON DELETE CASCADE,
  ADD CONSTRAINT `fk_comment_user` FOREIGN KEY (`user_id`) REFERENCES `users` (`id`) ON DELETE CASCADE;

--
-- Constraints for table `favorites`
--
ALTER TABLE `favorites`
  ADD CONSTRAINT `fk_favorite_recipe` FOREIGN KEY (`recipe_id`) REFERENCES `recipes` (`id`) ON DELETE CASCADE,
  ADD CONSTRAINT `fk_favorite_user` FOREIGN KEY (`user_id`) REFERENCES `users` (`id`) ON DELETE CASCADE;

--
-- Constraints for table `ingredients`
--
ALTER TABLE `ingredients`
  ADD CONSTRAINT `fk_ingredient_recipe` FOREIGN KEY (`recipe_id`) REFERENCES `recipes` (`id`) ON DELETE CASCADE;

--
-- Constraints for table `ratings`
--
ALTER TABLE `ratings`
  ADD CONSTRAINT `fk_rating_recipe` FOREIGN KEY (`recipe_id`) REFERENCES `recipes` (`id`) ON DELETE CASCADE,
  ADD CONSTRAINT `fk_rating_user` FOREIGN KEY (`user_id`) REFERENCES `users` (`id`) ON DELETE CASCADE;

--
-- Constraints for table `recipes`
--
ALTER TABLE `recipes`
  ADD CONSTRAINT `fk_recipe_category` FOREIGN KEY (`category_id`) REFERENCES `categories` (`id`),
  ADD CONSTRAINT `fk_recipe_user` FOREIGN KEY (`user_id`) REFERENCES `users` (`id`) ON DELETE CASCADE;

--
-- Constraints for table `social_media`
--
ALTER TABLE `social_media`
  ADD CONSTRAINT `fk_socialmedia_user` FOREIGN KEY (`user_id`) REFERENCES `users` (`id`) ON DELETE CASCADE;

--
-- Constraints for table `steps`
--
ALTER TABLE `steps`
  ADD CONSTRAINT `fk_step_recipe` FOREIGN KEY (`recipe_id`) REFERENCES `recipes` (`id`) ON DELETE CASCADE;

--
-- Constraints for table `user_recipes`
--
ALTER TABLE `user_recipes`
  ADD CONSTRAINT `fk_userrecipe_recipe` FOREIGN KEY (`recipe_id`) REFERENCES `recipes` (`id`) ON DELETE CASCADE,
  ADD CONSTRAINT `fk_userrecipe_user` FOREIGN KEY (`user_id`) REFERENCES `users` (`id`) ON DELETE CASCADE;
COMMIT;

/*!40101 SET CHARACTER_SET_CLIENT=@OLD_CHARACTER_SET_CLIENT */;
/*!40101 SET CHARACTER_SET_RESULTS=@OLD_CHARACTER_SET_RESULTS */;
/*!40101 SET COLLATION_CONNECTION=@OLD_COLLATION_CONNECTION */;
