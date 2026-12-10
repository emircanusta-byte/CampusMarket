<!DOCTYPE html>
<html lang="tr">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>CampusMarket</title>
<style>
* { box-sizing: border-box; }
body { font-family: Arial, sans-serif; background: #f1f5f9; color: #1e293b; margin: 0; }
header { background: #0f766e; color: white; padding: 30px; }
main { max-width: 1100px; margin: 25px auto; padding: 15px; }
.dashboard { display: grid; grid-template-columns: repeat(auto-fit, minmax(150px, 1fr)); gap: 15px; }
.card, section { background: white; padding: 22px; border-radius: 12px; margin-bottom: 20px; box-shadow: 0 3px 12px #00000010; }
.card h2 { color: #0f766e; }
table { width: 100%; border-collapse: collapse; }
td, th { padding: 15px; text-align: left; border-bottom: 1px solid #ddd; }
th { background: #f1f5f9; }
button, input, select { padding: 12px; border-radius: 6px; margin: 5px; font-size: 15px; }
input, select { border: 1px solid #cbd5e1; }
button { background: #0f766e; color: white; border: none; cursor: pointer; }
button:hover { background: #115e59; }
.kritik { color: #dc2626; font-weight: bold; }
.normal { color: #15803d; }
.bar { background: #e2e8f0; height: 22px; border-radius: 6px; margin: 8px 0 18px; overflow: hidden; }
.dolgu { background: #14b8a6; height: 100%; transition: width 0.4s; }
pre { background: #f1f5f9; padding: 20px; white-space: pre-wrap; line-height: 1.8; }
footer { text-align: center; padding: 25px; color: #64748b; }
</style>
</head>
<body>
<header>
    <h1>🛒 CampusMarket</h1>
    <p>Stok, Satış ve Veri Analiz Sistemi | V4.0</p>
</header>
<main>
<div class="dashboard">
    <div class="card">Ürün Çeşidi<h2 id="cesit">0</h2></div>
    <div class="card">Toplam Stok<h2 id="stok">0</h2></div>
    <div class="card">Satılan Ürün<h2 id="satilan">0</h2></div>
    <div class="card">Toplam Gelir<h2 id="gelir">0 TL</h2></div>
    <div class="card">Kritik Stok<h2 id="kritik">0</h2></div>
</div>
<section>
    <h2>📦 Ürün ve Stok Yönetimi</h2>
    <input type="text" id="arama" placeholder="Ürün ara..." oninput="guncelle()">
    <table>
        <thead><tr><th>Ürün</th><th>Fiyat</th><th>Stok</th><th>Satılan</th><th>Durum</th></tr></thead>
        <tbody id="tablo"></tbody>
    </table>
</section>
<section>
    <h2>💳 Satış İşlemleri</h2>
    <select id="urun"></select>
    <input type="number" id="adet" min="1" value="1">
    <button onclick="satisYap()">Satış Yap</button>
    <p id="mesaj"></p>
</section>
<section>
    <h2>📊 Satış Analizi</h2>
    <p id="enCokSatilan"></p>
    <div id="grafik"></div>
</section>
<section>
    <h2>📄 Satış Raporu</h2>
    <button onclick="raporOlustur()">Rapor Oluştur</button>
    <button onclick="raporIndir()">Raporu İndir</button>
    <button onclick="sifirla()">Sistemi Sıfırla</button>
    <pre id="rapor">Henüz rapor oluşturulmadı.</pre>
</section>
</main>
<footer>CampusMarket | Programlama Temelleri ve Algoritma | Git ve GitHub Projesi</footer>
<script>
// Ürün adı, fiyat, stok, satılan miktar
let urunler = [
    ["Kahve", 45, 20, 0],
    ["Sandviç", 75, 15, 0],
    ["Su", 10, 50, 0],
    ["Çikolata", 30, 4, 0]
];
const baslangic = JSON.stringify(urunler);

function guncelle() {
    let tablo = "";
    let secenek = "";
    let toplamStok = 0;
    let toplamSatis = 0;
    let toplamGelir = 0;
    let kritik = 0;
    let eskiSecim = document.getElementById("urun").value;
    let arama = document.getElementById("arama").value.toLocaleLowerCase("tr-TR");
    for (let i = 0; i < urunler.length; i++) {
        let u = urunler[i];
        let durum = u[2] < 5
            ? '<span class="kritik">Kritik</span>'
            : '<span class="normal">Yeterli</span>';
        if (u[0].toLocaleLowerCase("tr-TR").includes(arama)) {
            tablo += `<tr>
                <td>${u[0]}</td><td>${u[1]} TL</td>
                <td>${u[2]}</td><td>${u[3]}</td><td>${durum}</td>
            </tr>`;
        }
        secenek += `<option value="${i}">${u[0]} - ${u[1]} TL</option>`;
        toplamStok += u[2];
        toplamSatis += u[3];
        toplamGelir += u[1] * u[3];
        if (u[2] < 5) { kritik++; }
    }
    document.getElementById("tablo").innerHTML = tablo;
    document.getElementById("urun").innerHTML = secenek;
    if (eskiSecim !== "") { document.getElementById("urun").value = eskiSecim; }
    document.getElementById("cesit").textContent = urunler.length;
    document.getElementById("stok").textContent = toplamStok;
    document.getElementById("satilan").textContent = toplamSatis;
    document.getElementById("gelir").textContent = toplamGelir + " TL";
    document.getElementById("kritik").textContent = kritik;
    grafikOlustur();
}

// Satış işlemi
function satisYap() {
    let i = Number(document.getElementById("urun").value);
    let adet = Number(document.getElementById("adet").value);
    let u = urunler[i];
    let mesaj = document.getElementById("mesaj");
    if (!Number.isInteger(adet) || adet <= 0) {
        mesaj.textContent = "Geçersiz satış miktarı!";
        mesaj.style.color = "red";
    } else if (adet > u[2]) {
        mesaj.textContent = "Yetersiz stok!";
        mesaj.style.color = "red";
    } else {
        u[2] -= adet;
        u[3] += adet;
        let tutar = adet * u[1];
        mesaj.textContent = adet + " adet " + u[0] + " satıldı. Tutar: " + tutar + " TL";
        mesaj.style.color = "green";
        document.getElementById("rapor").textContent = "Veriler güncellendi. Yeni rapor oluşturunuz.";
        guncelle();
    }
}

// Satış grafiği
function grafikOlustur() {
    let grafik = "";
    let maksimum = 1;
    let enCok = "";
    let enFazla = 0;
    for (let u of urunler) {
        let gelir = u[1] * u[3];
        if (gelir > maksimum) { maksimum = gelir; }
        if (u[3] > enFazla) { enFazla = u[3]; enCok = u[0]; }
    }
    for (let u of urunler) {
        let gelir = u[1] * u[3];
        let oran = gelir / maksimum * 100;
        grafik += `<strong>${u[0]}: ${gelir} TL</strong>
            <div class="bar"><div class="dolgu" style="width:${oran}%"></div></div>`;
    }
    document.getElementById("grafik").innerHTML = grafik;
    document.getElementById("enCokSatilan").textContent = enFazla > 0
        ? "En çok satılan ürün: " + enCok
        : "Henüz satış yapılmadı.";
}

// Rapor oluşturma
function raporOlustur() {
    let rapor = "CAMPUS MARKET SATIŞ RAPORU\n";
    rapor += new Date().toLocaleString("tr-TR") + "\n";
    rapor += "========================\n\n";
    let toplamGelir = 0;
    let toplamSatis = 0;
    for (let u of urunler) {
        let gelir = u[1] * u[3];
        rapor += "Ürün: " + u[0] + "\n";
        rapor += "Kalan stok: " + u[2] + "\n";
        rapor += "Satılan: " + u[3] + "\n";
        rapor += "Gelir: " + gelir + " TL\n";
        if (u[2] < 5) { rapor += "UYARI: Kritik stok!\n"; }
        rapor += "------------------------\n";
        toplamGelir += gelir;
        toplamSatis += u[3];
    }
    rapor += "\nToplam satış: " + toplamSatis;
    rapor += "\nToplam gelir: " + toplamGelir + " TL";
    document.getElementById("rapor").textContent = rapor;
    return rapor;
}

// Raporu dosya olarak indirme
function raporIndir() {
    let metin = raporOlustur();
    let dosya = new Blob([metin], {type: "text/plain;charset=utf-8"});
    let adres = URL.createObjectURL(dosya);
    let link = document.createElement("a");
    link.href = adres;
    link.download = "campusmarket_rapor.txt";
    document.body.appendChild(link);
    link.click();
    link.remove();
    setTimeout(() => URL.revokeObjectURL(adres), 1000);
}

// Sistemi sıfırlama
function sifirla() {
    if (!confirm("Tüm satışlar sıfırlansın mı?")) { return; }
    urunler = JSON.parse(baslangic);
    document.getElementById("mesaj").textContent = "";
    document.getElementById("arama").value = "";
    document.getElementById("adet").value = 1;
    document.getElementById("rapor").textContent = "Henüz rapor oluşturulmadı.";
    guncelle();
}
guncelle();
</script>
</body>
</html>
