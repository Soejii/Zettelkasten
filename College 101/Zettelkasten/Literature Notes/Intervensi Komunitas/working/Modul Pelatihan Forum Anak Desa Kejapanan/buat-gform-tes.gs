// Membuat Google Form "Tes Awal dan Tes Akhir" untuk modul pelatihan Forum Anak.
// Cara pakai: buka script.google.com > Proyek baru > tempel semua isi file ini > Simpan > Jalankan "buatForm".
// Izinkan akses saat diminta. Tautan form muncul di Log eksekusi (Ctrl+Enter atau menu Eksekusi).

// Jabatan sesuai SK Forum Anak Desa Kejapanan, 2 Juli 2025.
const JABATAN = ['Ketua', 'Wakil Ketua', 'Sekretaris', 'Wakil Sekretaris', 'Bendahara', 'Wakil Bendahara', 'Anggota'];

function buatForm() {
  const form = FormApp.create('Tes Awal dan Tes Akhir Pengurus Forum Anak Desa Kejapanan');
  form.setDescription('Kerjakan sendiri. Tidak ada jawaban yang membuatmu dihukum. Tulis apa yang kamu tahu sekarang.');
  form.setIsQuiz(true);
  form.setCollectEmail(false);

  form.addMultipleChoiceItem()
    .setTitle('Tes yang dikerjakan')
    .setChoiceValues(['Tes awal', 'Tes akhir'])
    .setRequired(true);
  form.addMultipleChoiceItem()
    .setTitle('Kode peserta')
    .setChoiceValues(['Peserta A', 'Peserta B', 'Peserta C', 'Peserta D', 'Peserta E'])
    .setRequired(true);

  form.addPageBreakItem()
    .setTitle('Bagian A. Jabatan di Forum Anak Kalian')
    .setHelpText('Untuk setiap jabatan, isi tugasnya dan apa yang dibutuhkan orang yang memegang jabatan itu.');
  JABATAN.forEach(function (j) {
    form.addParagraphTextItem()
      .setTitle(j + ': apa tugasnya?')
      .setPoints(2);
    form.addParagraphTextItem()
      .setTitle(j + ': apa yang dibutuhkan? (harus tahu apa, bisa apa, bersikap bagaimana)')
      .setPoints(2);
  });

  form.addPageBreakItem()
    .setTitle('Bagian B. Kasus')
    .setHelpText('Forum Anak ingin mengadakan kerja bakti di lingkungan desa bulan depan.');
  [
    'Bagaimana kalian memutuskan kegiatan ini bersama pengurus lain? Tuliskan langkah-langkahnya.',
    'Buat pembagian tugasnya: siapa mengerjakan apa, dan kapan harus selesai.',
    'Tuliskan apa saja yang dibutuhkan untuk kegiatan ini dan perkiraan biayanya.',
    'Kepada siapa usulan kegiatan ini kalian sampaikan, dan bagaimana cara menyampaikannya?'
  ].forEach(function (q) {
    form.addParagraphTextItem().setTitle(q).setPoints(2);
  });

  Logger.log('Tautan untuk peserta: ' + form.getPublishedUrl());
  Logger.log('Tautan untuk mengedit: ' + form.getEditUrl());
}
