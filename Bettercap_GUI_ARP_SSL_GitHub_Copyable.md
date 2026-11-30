# Bettercap GUI Practical: UI, ARP, SSL/TLS

> **Lab scope:** Use only your own Kali and target VMs on an isolated VirtualBox Host-only/Internal Network. This walkthrough covers opening the UI, logging in, and inspecting modules. It does not provide steps to activate ARP poisoning or HTTPS downgrade/credential interception.

## 1. Open Bettercap and its GUI

### A. Identify the lab interface
On Kali, open Terminal:

```bash
ip -br addr
```

Find the interface connected to your isolated lab network (your notes use `eth0`; use the actual interface name).

### B. Start Bettercap
```bash
sudo bettercap -iface eth0
```

Replace `eth0` if your interface is different.

### C. Follow your class-note sequence
At the Bettercap prompt, enter:

```text
help
net.probe
net.show
help arp.spoof
```

Then use your notes:

```text
Caplets
H + Tab
Using GUI
Bettercap UI
User
Pass
```

- `Caplets` / `H + Tab`: use the caplet list and tab-completion shown by your installed Bettercap version to locate the UI caplet/command supplied for your lab.
- Start the UI using the exact UI caplet or command provided by your instructor or installed setup.
- Open the **UI address printed by Bettercap or your lab instructions** in Kali Firefox. The address and port can differ by installation, so do not assume a default.
- Enter the **User** and **Pass** supplied by your instructor or lab configuration. These are not universal Bettercap credentials.

If the UI does not open, check the Bettercap console for the URL, port, and startup errors. Make sure Kali’s browser is opening the UI on the same lab machine and that the UI service is running.

## 2. GUI: ARP module (safe inspection)

1. In the Bettercap UI, open the module/tools area.
2. Find the module named `arp.spoof` (use the module search if available).
3. Open its details/help panel and review the options shown by your installed version.
4. Do not press Start/Enable or apply a target/duplex configuration for poisoning. Those actions can redirect another device’s traffic.
5. For your observation screenshot, use the hosts/discovery view and record the Kali and Ubuntu lab hosts.
6. Open Wireshark on the lab interface and use this display filter:

```text
arp
```

Observe normal ARP request/reply packets between your own VMs. Record IP-to-MAC resolution.

## 3. GUI: SSL/TLS and SSL-stripping concept (safe inspection)

1. In the UI module/tools area, look for the proxy or TLS-related module shown by your Bettercap version (for example, `https.proxy` if present).
2. Open its details/help panel and note its purpose and available options.
3. Do not enable a downgrade/strip mode, redirect another device, or capture credentials.
4. In Wireshark, inspect your own lab traffic using:

```text
http
tls
```

HTTP may expose page content. TLS application data is encrypted. Explain in your report that SSL stripping is a downgrade/MITM concept and that HSTS, HTTPS-only mode, HTTPS redirects, and certificate validation help defend against it.

## 4. What to write in the practical record

- Bettercap interface used
- Host discovery output from `net.probe` / `net.show`
- Screenshot of the UI opened and logged in
- Screenshot of `arp.spoof` module help/details (not an active poisoning session)
- ARP request/reply observation in Wireshark
- Screenshot or notes identifying the TLS-related module
- HTTP vs TLS packet observation
- Defenses: HSTS, HTTPS-only, redirects, certificate validation

## 5. GitHub copy/paste tip

Upload this `.md` file next to the PDF. On GitHub, open the Markdown file and use the code-block copy button (or select/copy the code directly). GitHub’s PDF preview may not provide convenient text selection even when the PDF contains selectable text.
