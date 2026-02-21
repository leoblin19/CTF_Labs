<html>
<head><title>CTF: Поиск</title></head>
<body>
    <h2>Поиск по товарам</h2>
    <form method="GET" action="">
        <input type="text" name="query" placeholder="Введите название...">
        <input type="submit" value="Найти">
    </form>
    <hr>
    <?php
    if (isset($_GET['query'])) {
        // Уязвимость здесь: данные из GET-запроса выводятся напрямую в HTML без фильтрации
        echo "Результаты по запросу: " . $_GET['query'];
    }
    ?>
</body>
</html>
