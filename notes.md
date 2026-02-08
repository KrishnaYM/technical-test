## Catatan Refactor

Refactor ini saya lakukan untuk merapikan struktur kode tanpa mengubah cara kerja aplikasi yang sudah ada. Kode dipisah berdasarkan fungsinya supaya lebih rapi dan gampang dipahami. Logika embedding saya pindahkan ke folder "services" karena itu bagian yang berdiri sendiri dan kemungkinan bisa berubah. Untuk penyimpanan data, saya pisahkan ke folder "storage" agar urusan simpan dan ambil data tidak tercampur dengan logic API atau alur RAG.

Salah satu trade-off yang saya pertimbangkan adalah seberapa jauh refactor dilakukan. Supaya tetap aman dan tidak mengubah behavior aplikasi, saya memilih untuk tidak membuat desain atau abstraksi baru yang berlebihan. Saya lebih fokus memindahkan kode yang sudah ada ke struktur yang lebih jelas, walaupun masih banyak hal yang bisa dikembangkan kedepannya.

Dengan struktur seperti ini, kode jadi lebih mudah dibaca dan dirawat. Setiap bagian punya tugas yang jelas, jadi kalau nanti mau debug, nambah fitur, atau ganti komponen (misalnya penyimpanan atau embedding), dampaknya ke bagian lain jadi lebih kecil.
