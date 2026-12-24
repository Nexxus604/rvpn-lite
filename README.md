# R-VPN Lite

Приложение VPN-сервиса R-VPN+: одна кнопка, а сервер и способ подключения для вашей сети приложение выбирает само. Lite принимает действующую подписку R-VPN+ или R-VPN Classic. У связанных аккаунтов действует одна подписка с более поздней датой окончания.

**Основной сайт загрузки — [download.plus.rvpn.space/lite](https://download.plus.rvpn.space/lite/).** Здесь резервная копия тех же файлов: каждая новая версия появляется в [Releases](https://github.com/Nexxus604/rvpn-lite/releases/latest) в течение часа после выхода на сайте.

## Что внутри

- **VPN на одну кнопку.** Сервер и способ подключения приложение выбирает само.
- **Мессенджер с максимальной защитой.** Lite Messenger: чаты, группы, аудио- и видеозвонки со сквозным шифрованием, прочитать их не можем даже мы. Бесплатно, работает без VPN и без подписки.

## Скачать

| Система | Файл |
| --- | --- |
| Android | [R-VPN-Lite.apk](https://github.com/Nexxus604/rvpn-lite/releases/latest/download/R-VPN-Lite.apk) |
| Windows 10 и 11 (x64) | [R-VPN-Lite-Windows-x64.exe](https://github.com/Nexxus604/rvpn-lite/releases/latest/download/R-VPN-Lite-Windows-x64.exe) |
| Ubuntu 24.04 и новее (64 бит) | [R-VPN-Lite_amd64.deb](https://github.com/Nexxus604/rvpn-lite/releases/latest/download/R-VPN-Lite_amd64.deb) — `sudo apt install ./R-VPN-Lite_amd64.deb` |
| Fedora 39 и новее, AlmaLinux и Rocky 10 (64 бит) | [R-VPN-Lite.x86_64.rpm](https://github.com/Nexxus604/rvpn-lite/releases/latest/download/R-VPN-Lite.x86_64.rpm) — `sudo dnf install ./R-VPN-Lite.x86_64.rpm` |
| Роутеры с OpenWrt 24.10 и 25.12 | установка одной командой — [ниже](#роутеры) |
| macOS | [R-VPN-Lite-macOS.dmg](https://github.com/Nexxus604/rvpn-lite/releases/latest/download/R-VPN-Lite-macOS.dmg) |
| iPhone и iPad | Инструкции для Happ и INCY доступны в боте |

Если телефон спросит, разрешить ли установку из браузера или Telegram, — разрешите. В свойствах установщика Windows на вкладке «Цифровые подписи» можно проверить подпись издателя.

## Как войти

В версии 0.3.18 доступны три способа входа.

- **Telegram ID или @username.** Нажмите «Старт» в [@rvpnplus_bot](https://t.me/rvpnplus_bot). Введите в Lite свой числовой ID или имя пользователя Telegram, нажмите «Войти» и введите шесть цифр из сообщения бота. ID можно скопировать в боте из строки «🆔 Ваш ID».
- **Email Classic.** Введите адрес почты и четыре цифры из письма Classic. Если адрес новый, Classic зарегистрирует аккаунт.

После входа нажмите кнопку подключения. Для всех трёх способов доступен режим «Авто».

## Роутеры

Подключитесь к роутеру по SSH (`ssh root@192.168.1.1`) и выполните команду — она сама выберет пакет под процессор роутера:

```sh
wget -qO- https://download.plus.rvpn.space/lite/install-router.sh | sh
```

Если основной сайт не открывается, та же установка с GitHub:

```sh
wget -qO- https://github.com/Nexxus604/rvpn-lite/releases/latest/download/install-router.sh | RVPN_BASE=https://github.com/Nexxus604/rvpn-lite/releases/latest/download sh
```

Затем в настройках роутера откройте «Службы» → «R-VPN Lite» и выберите вход по Telegram ID, @username или почте Classic. Код придёт в бот или на почту соответственно. Подходят роутеры с OpenWrt 24.10 или 25.12 и флеш-памятью от 32 МБ; роутер займёт одно устройство в подписке.

## Проверка файлов

В каждом выпуске есть `SHA256SUMS` — те же контрольные суммы, что на основном сайте: `sha256sum -c SHA256SUMS --ignore-missing`.

## Поддержка

Бот [@rvpnplus_bot](https://t.me/rvpnplus_bot) или support@rocketvpn.net.

## Лицензия

R-VPN Lite — закрытое программное обеспечение Xenex Networks LLC ([LICENSE.md](LICENSE.md)), исходный код не публикуется. Сторонние компоненты и их лицензии — [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md).

---

## English

R-VPN Lite is the app of the R-VPN+ VPN service: one button, and the app picks the server and the protocol that work in your network. It accepts an active R-VPN+ or R-VPN Classic subscription. Linked accounts share the later expiry date.

The main download site is [download.plus.rvpn.space/lite](https://download.plus.rvpn.space/lite/); this repository keeps a backup copy of the same files in [Releases](https://github.com/Nexxus604/rvpn-lite/releases/latest), updated within an hour of every release. Builds: Android, Windows 10/11 (x64), Ubuntu 24.04+ (.deb), Fedora 39+ / AlmaLinux / Rocky 10 (.rpm), macOS (.dmg), and routers with OpenWrt 24.10 / 25.12. In 0.3.18, enter your Telegram ID or @username and the six-digit code from the bot. For Classic, enter your email and the four-digit code from the email. All three sign-in methods support Auto mode.
