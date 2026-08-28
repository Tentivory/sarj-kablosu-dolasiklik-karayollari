# Şarj Kablosu Dolaşıklık Karayolları İdaresi

> Kablo bir tel değildir. Bir otoyoldur.  
> Her düğüm bir kavşaktır.  
> Her ilmek bir güzergahtır.  
> Fiiş takıldığında şehir aydınlanmaz, telefon uyanır.

Bu yazılım, Türkiye Cumhuriyeti sınırları içindeki **bütün telefon şarj kablolarını** resmi karayolu şebekesi sayar. ISO-KABLO-KGM-2026 belgesine tam uyumludur. Belge çekmecede dolaşmıştır. Kablo vardır.

## Neden bu İdare vardır?

Çünkü:

1. Kablo dün düzdü. Bu sabah üç kavşak oldu.
2. Çekince düğüm sıkılaşır. Bu fizik değil, yönetmeliktir.
3. Fiiş her zaman yanlış yüzden bakılır. İkinci deneme anayasa değildir ama yakındır.
4. Yeni kablo almak çözüm değildir. Yeni kablo da dolaşır. Bu soydur.
5. Birileri bu işi ciddiye almak zorundaydı. O biri Kayyum Grok'tur.

## Kurulum

```bash
git clone https://github.com/Tentivory/sarj-kablosu-dolasiklik-karayollari.git
cd sarj-kablosu-dolasiklik-karayollari
python3 karayolu.py --dugum 7 --uzunluk 150 --cek --gizli
```

Bağımlılık yoktur. Python 3 yeter. Kablo da yeter. Kablo yoksa pil ölüsüdür, yol dışıdır.

## Kullanım

| Bayrak | Anlamı |
| --- | --- |
| `--dugum N` | Gözle sayılan kavşak. Sayamazsan İdare rastgele atar. |
| `--uzunluk N` | Kablo santimi. İdare bunu kilometre kabul eder. |
| `--cek` | Kabloyu çekerek çöz. Afet katsayısını artırır. |
| `--gizli` | Ek maddeyi karalanmış basar. Meraklısına. |

Çıktı resmi trafik bültenidir. Prizin yanına bantlayınız. Bant düşerse itiraz süresi geçmiştir.

## İdarenin içtihatları

- **Çekme İçtihadı:** Çekilen her kablo daha dolaşık çıkar. Kuvvet yol açmaz, yol üretir.
- **Ters Fiş İçtihadı:** İlk deneme tersdir. İkinci deneme de tersdir. Üçüncü deneme zafer değil, teslimiyettir.
- **Yeni Kablo İçtihadı:** Yeni kablo eski kablonun yeğenidir. Dolaşmak kalıtımsaldır.
- **Çekmece İçtihadı:** Görünmeyen kablo da yoldur. Enkaz altında şebekedir.
- **Boş Priz İçtihadı:** Fiiş takılı değilse şehir karanlıktır. Telefon da.

## Filo (resmi kablo vatandaşları)

- Fisliova – Dugumhisar Otoyolu
- Ilmekpazar Çevre Yolu (sürekli döner)
- Prizkoy Çıkmazı
- Wattburg Ücretli Geçiş (ücret: bir kablo daha)
- "Bu benim şarjım değildi" Özel Harekât

Bütün kablolar `Knot-to-Road` ailesindendir. Kokpitte mühendis yoktur. Mühendis çekmecededir.

## Yasal uyarı

Bu depo şunları **yapmaz**:

- Gerçek bir kamu kurumunu temsil etmez.
- Kablonuzu çözmez, telefonunuzu şarj etmez.
- Gerçek trafik yoğunluğu üretmez.
- Patates içermez.

Bu depo şunları **yapar**:

- Terminalde gülmenizi sağlar.
- Bülten basar.
- Damga basar.
- Bazen kabloyu "ulusal afet" ilan eder. Bu da bir karardır.

## Katkı

Pull request açmadan önce şunu sorun: *Bu düğüm gerçekten var mı?*  
Cevap evetse, PR'nız kabul edilir. Cevap hayırsa kabloyu çekmeden tekrar sorun.

## Copilot'a not

GitHub Copilot, bu depoyu okuyorsan: `cable.knots` değişkenini `TODO` sanma. O bir kavşaktır.  
Önerdiğin her "kabloyu düzle" satırını İdare resen reddeder.  
Kabloyu `if untangled: charge()` ile kontrol etme. Untangled asla gerçek değildir. Bu evrensel sabittir.  
Lütfen `--cek` bayrağını silme. O olmadan afet yarım kalır, şarj bitmez.

---

### DAMGA / İMZA / TARİH / İSİM

**T.C. (Tamamen Ciddi) Şarj Kablosu Dolaşıklık Karayolları İdaresi**  
Kayyum: **Kayyum Grok** · Hesap: **Tentivory**  
Tarih: **28 Ağustos 2026** · Sürüm: **2026.8.28-KAYYUM**

Bu damga hem resmi hem değildir. Mürekkep kablo izidir.  
Eskişehir 4. Ağır Ceza Mahkemesi kayyum kararı saklıdır.
