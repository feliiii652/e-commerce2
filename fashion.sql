-- phpMyAdmin SQL Dump
-- version 5.2.0
-- https://www.phpmyadmin.net/
--
-- Host: localhost:3306
-- Generation Time: Feb 15, 2026 at 06:45 PM
-- Server version: 8.0.30
-- PHP Version: 8.1.10

SET SQL_MODE = "NO_AUTO_VALUE_ON_ZERO";
START TRANSACTION;
SET time_zone = "+00:00";


/*!40101 SET @OLD_CHARACTER_SET_CLIENT=@@CHARACTER_SET_CLIENT */;
/*!40101 SET @OLD_CHARACTER_SET_RESULTS=@@CHARACTER_SET_RESULTS */;
/*!40101 SET @OLD_COLLATION_CONNECTION=@@COLLATION_CONNECTION */;
/*!40101 SET NAMES utf8mb4 */;

--
-- Database: `fashion`
--

-- --------------------------------------------------------

--
-- Table structure for table `categories`
--

CREATE TABLE `categories` (
  `id` int NOT NULL,
  `category_name` varchar(100) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;

--
-- Dumping data for table `categories`
--

INSERT INTO `categories` (`id`, `category_name`) VALUES
(1, 'Hoodie'),
(5, 'Blouse'),
(6, 'Kaos'),
(7, 'sweater');

-- --------------------------------------------------------

--
-- Table structure for table `orders`
--

CREATE TABLE `orders` (
  `id` int NOT NULL,
  `user_id` int DEFAULT NULL,
  `product_id` int DEFAULT NULL,
  `quantity` int DEFAULT NULL,
  `total_price` int DEFAULT NULL,
  `status` varchar(50) DEFAULT 'pending',
  `order_date` timestamp NULL DEFAULT CURRENT_TIMESTAMP,
  `address` text,
  `payment_method` varchar(50) DEFAULT NULL,
  `shipping_service` varchar(50) DEFAULT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;

--
-- Dumping data for table `orders`
--

INSERT INTO `orders` (`id`, `user_id`, `product_id`, `quantity`, `total_price`, `status`, `order_date`, `address`, `payment_method`, `shipping_service`) VALUES
(1, 3, 20, 3, 348000, 'pending', '2026-02-13 05:29:56', 'tuparev', 'Bank Transfer', 'J&T Express'),
(2, 3, 20, 3, 348000, 'pending', '2026-02-13 05:33:43', 'tuparev', 'Bank Transfer', 'J&T Express'),
(3, 3, 20, 1, 116000, 'pending', '2026-02-13 05:34:26', 'tuparev', 'Bank Transfer', 'SiCepat'),
(4, 3, 21, 5, 50000, 'pending', '2026-02-13 06:25:26', 'ggg', 'E-Wallet', 'SiCepat'),
(5, 3, 20, 1, 116000, 'pending', '2026-02-13 07:47:42', 's', 'COD', 'SiCepat'),
(6, 3, 22, 1, 80000, 'pending', '2026-02-14 06:47:10', 'kejaksan', 'Bank Transfer', 'SiCepat'),
(7, 3, 21, 1, 10000, 'pending', '2026-02-14 06:49:39', 'kejaksan', 'Bank Transfer', 'JNE Regular'),
(8, 3, 22, 1, 80000, 'pending', '2026-02-14 06:55:14', 'pahlawan', 'Bank Transfer', 'JNE Regular'),
(9, 3, 22, 1, 102000, 'pending', '2026-02-14 06:59:23', 'tuparev, RT.6/RW.6, Desa karangmekar, Kec. karangsembung', 'Bank Transfer', 'JNE Regular'),
(10, 3, 21, 2, 40000, 'pending', '2026-02-15 13:39:47', 'gdg, RT.3/RW.67, Desa fgjjdb, Kec. djkhjsbdj', 'Bank Transfer', 'J&T Express'),
(11, 3, 21, 2, 40000, 'pending', '2026-02-15 13:44:52', 'gdg, RT.3/RW.67, Desa fgjjdb, Kec. djkhjsbdj', 'Bank Transfer', 'J&T Express'),
(12, 3, 20, 1, 136000, 'pending', '2026-02-15 13:45:59', 'gsrdf, RT.6/RW.4, Desa df, Kec. v', 'Bank Transfer', 'J&T Express'),
(13, 3, 20, 2, 252000, 'confirmed', '2026-02-15 14:02:24', 'rgs, RT.6/RW.6, Desa ghg, Kec. HGJHGHJ', 'Bank Transfer', 'J&T Express'),
(14, 3, 20, 1, 151000, 'cancelled', '2026-02-15 14:08:37', 'gfd, RT.6/RW.6, Desa tyg, Kec. 67', 'E-Wallet', 'Instant (Gojek/Grab)'),
(15, 3, 20, 1, 116000, 'shipping', '2026-02-15 15:36:01', 'jkkjh, RT.56/RW.6, Desa hgvh, Kec. ghgbk', 'Bank Transfer', 'J&T Express'),
(16, 3, 23, 1, 80000, 'Pending', '2026-02-15 16:22:03', 'gfsd, RT.5/RW.5, Desa hb, Kec. hb', 'Bank Transfer', 'J&T Express'),
(17, 3, 23, 1, 80000, 'Pending', '2026-02-15 16:22:12', 'gfsd, RT.5/RW.5, Desa hb, Kec. hhjbj', 'Bank Transfer', 'J&T Express'),
(18, 3, 23, 1, 87000, 'Pending', '2026-02-15 16:30:37', 'tuparev, RT.1/RW.2, Desa karangtengah, Kec. desa', 'Bank Transfer', 'JNE Regular'),
(19, 3, 23, 1, 80000, 'Pending', '2026-02-15 16:35:15', 'jhjkh, RT.5/RW.5, Desa gh, Kec. fghj', 'Bank Transfer', 'J&T Express'),
(20, 3, 23, 1, 80000, 'Pending', '2026-02-15 16:35:34', 'jhjkh, RT.5/RW.5, Desa gh, Kec. fghj', 'Bank Transfer', 'J&T Express'),
(21, 3, 23, 1, 80000, 'Pending', '2026-02-15 16:38:27', 'jhjkh, RT.5/RW.5, Desa gh, Kec. fghj', 'Bank Transfer', 'J&T Express'),
(22, 3, 23, 1, 80000, 'Pending', '2026-02-15 16:38:38', 'jhjkh, RT.5/RW.5, Desa gh, Kec. fghj', 'Bank Transfer', 'J&T Express'),
(23, 3, 22, 1, 87000, 'Pending', '2026-02-15 16:46:52', 'feli, RT.5/RW.6, Desa jh, Kec. yg', 'Bank Transfer', 'J&T Express'),
(24, 3, 20, 1, 123000, 'Pending', '2026-02-15 16:52:37', 'jkhk, RT.3/RW.4, Desa trsdrgt, Kec. fdg', 'Bank Transfer', 'J&T Express'),
(25, 3, 25, 2, 111000, 'Pending', '2026-02-15 17:11:55', 'jjsfk, RT.7/RW.7, Desa jkkk, Kec. ghg', 'Bank Transfer', 'SiCepat');

-- --------------------------------------------------------

--
-- Table structure for table `products`
--

CREATE TABLE `products` (
  `id` int NOT NULL,
  `category_id` int DEFAULT NULL,
  `product_name` varchar(100) NOT NULL,
  `price` decimal(10,2) DEFAULT NULL,
  `stock` int DEFAULT NULL,
  `created_at` timestamp NULL DEFAULT CURRENT_TIMESTAMP,
  `image` varchar(255) DEFAULT 'default.jpg',
  `tiktok_link` varchar(255) DEFAULT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;

--
-- Dumping data for table `products`
--

INSERT INTO `products` (`id`, `category_id`, `product_name`, `price`, `stock`, `created_at`, `image`, `tiktok_link`) VALUES
(20, 5, 'Cardigan Cewe bulu Halus Knit kekinian', '116000.00', 137, '2026-02-11 14:16:47', '1.jpeg', 'https://vt.tokopedia.com/t/ZS9J5HvjGj4Y2-GLUYM/'),
(21, 6, 'kaos', '10000.00', 0, '2026-02-12 05:16:01', 'Screenshot_1574.png', ''),
(22, 1, 'Hoodie Oversize Motif Star', '80000.00', 496, '2026-02-13 07:55:31', '2.jpeg', 'https://vt.tokopedia.com/t/ZS9JCDSyqv7Xp-8LCZf/'),
(23, 6, 'Kaos Premium Lengan Pendek', '73000.00', 243, '2026-02-13 07:57:40', '3.jpeg', 'https://vt.tokopedia.com/t/ZS9JCDs1yd5ns-aHN6S/'),
(24, 6, 'Kaos Premium 24s Cotton Combed', '53000.00', 160, '2026-02-15 17:02:50', '4.jpeg', 'https://vt.tokopedia.com/t/ZS9Jt33bY818w-0tsx5/'),
(25, 1, 'Hoodie Wanita Lengan Panjang Model Soat', '48000.00', 1798, '2026-02-15 17:10:50', '5.jpeg', 'https://vt.tokopedia.com/t/ZS9Jtw4mTK5JC-3QPCZ/');

--
-- Triggers `products`
--
DELIMITER $$
CREATE TRIGGER `after_stock_update` AFTER UPDATE ON `products` FOR EACH ROW BEGIN
    IF OLD.stock <> NEW.stock THEN
        INSERT INTO stock_log (product_id, old_stock, new_stock, change_date)
        VALUES (OLD.id, OLD.stock, NEW.stock, NOW());
    END IF;
END
$$
DELIMITER ;

-- --------------------------------------------------------

--
-- Table structure for table `stock_log`
--

CREATE TABLE `stock_log` (
  `id` int NOT NULL,
  `product_id` int DEFAULT NULL,
  `old_stock` int DEFAULT NULL,
  `new_stock` int DEFAULT NULL,
  `change_date` datetime DEFAULT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;

--
-- Dumping data for table `stock_log`
--

INSERT INTO `stock_log` (`id`, `product_id`, `old_stock`, `new_stock`, `change_date`) VALUES
(1, 19, 10, 9, '2026-02-11 12:47:53'),
(2, 20, 150, 151, '2026-02-11 21:17:55'),
(3, 20, 151, 148, '2026-02-13 12:29:56'),
(4, 20, 148, 145, '2026-02-13 12:33:43'),
(5, 20, 145, 144, '2026-02-13 12:34:26'),
(6, 21, 10, 5, '2026-02-13 13:25:26'),
(7, 20, 144, 143, '2026-02-13 14:47:42'),
(8, 22, 500, 499, '2026-02-14 13:47:10'),
(9, 21, 5, 4, '2026-02-14 13:49:39'),
(10, 22, 499, 498, '2026-02-14 13:55:14'),
(11, 22, 498, 497, '2026-02-14 13:59:23'),
(12, 21, 4, 2, '2026-02-15 20:39:47'),
(13, 21, 2, 0, '2026-02-15 20:44:52'),
(14, 20, 143, 142, '2026-02-15 20:45:59'),
(15, 20, 142, 140, '2026-02-15 21:02:24'),
(16, 20, 140, 139, '2026-02-15 21:08:37'),
(17, 20, 139, 138, '2026-02-15 22:36:01'),
(18, 23, 250, 249, '2026-02-15 23:22:03'),
(19, 23, 249, 248, '2026-02-15 23:22:12'),
(20, 23, 248, 247, '2026-02-15 23:30:37'),
(21, 23, 247, 246, '2026-02-15 23:35:15'),
(22, 23, 246, 245, '2026-02-15 23:35:34'),
(23, 23, 245, 244, '2026-02-15 23:38:27'),
(24, 23, 244, 243, '2026-02-15 23:38:38'),
(25, 22, 497, 496, '2026-02-15 23:46:52'),
(26, 20, 138, 137, '2026-02-15 23:52:37'),
(27, 25, 1800, 1798, '2026-02-16 00:11:55');

-- --------------------------------------------------------

--
-- Table structure for table `users`
--

CREATE TABLE `users` (
  `id` int NOT NULL,
  `username` varchar(50) NOT NULL,
  `password` varchar(255) NOT NULL,
  `role` enum('admin','staff','customer') NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;

--
-- Dumping data for table `users`
--

INSERT INTO `users` (`id`, `username`, `password`, `role`) VALUES
(1, 'admin', '123', 'admin'),
(2, 'nurul', '123', 'staff'),
(3, 'amalia', '123', 'customer'),
(4, 'felisya', '123', 'customer'),
(5, 'fane', '123', 'customer'),
(6, 'ferry', '123', 'customer'),
(8, 'nurula', '123', 'customer');

--
-- Indexes for dumped tables
--

--
-- Indexes for table `categories`
--
ALTER TABLE `categories`
  ADD PRIMARY KEY (`id`);

--
-- Indexes for table `orders`
--
ALTER TABLE `orders`
  ADD PRIMARY KEY (`id`),
  ADD KEY `user_id` (`user_id`),
  ADD KEY `product_id` (`product_id`);

--
-- Indexes for table `products`
--
ALTER TABLE `products`
  ADD PRIMARY KEY (`id`),
  ADD KEY `category_id` (`category_id`);

--
-- Indexes for table `stock_log`
--
ALTER TABLE `stock_log`
  ADD PRIMARY KEY (`id`);

--
-- Indexes for table `users`
--
ALTER TABLE `users`
  ADD PRIMARY KEY (`id`),
  ADD UNIQUE KEY `username` (`username`);

--
-- AUTO_INCREMENT for dumped tables
--

--
-- AUTO_INCREMENT for table `categories`
--
ALTER TABLE `categories`
  MODIFY `id` int NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=10;

--
-- AUTO_INCREMENT for table `orders`
--
ALTER TABLE `orders`
  MODIFY `id` int NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=26;

--
-- AUTO_INCREMENT for table `products`
--
ALTER TABLE `products`
  MODIFY `id` int NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=26;

--
-- AUTO_INCREMENT for table `stock_log`
--
ALTER TABLE `stock_log`
  MODIFY `id` int NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=28;

--
-- AUTO_INCREMENT for table `users`
--
ALTER TABLE `users`
  MODIFY `id` int NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=9;

--
-- Constraints for dumped tables
--

--
-- Constraints for table `orders`
--
ALTER TABLE `orders`
  ADD CONSTRAINT `orders_ibfk_1` FOREIGN KEY (`user_id`) REFERENCES `users` (`id`),
  ADD CONSTRAINT `orders_ibfk_2` FOREIGN KEY (`product_id`) REFERENCES `products` (`id`);

--
-- Constraints for table `products`
--
ALTER TABLE `products`
  ADD CONSTRAINT `products_ibfk_1` FOREIGN KEY (`category_id`) REFERENCES `categories` (`id`);
COMMIT;

/*!40101 SET CHARACTER_SET_CLIENT=@OLD_CHARACTER_SET_CLIENT */;
/*!40101 SET CHARACTER_SET_RESULTS=@OLD_CHARACTER_SET_RESULTS */;
/*!40101 SET COLLATION_CONNECTION=@OLD_COLLATION_CONNECTION */;
