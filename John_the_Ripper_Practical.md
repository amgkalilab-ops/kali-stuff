# John the Ripper Practical

## Aim
To demonstrate password hash cracking using John the Ripper on a sample hash.

## 1. Generate a sample MD5 hash
Run in Kali Linux:

```bash
echo -n "hello123" | md5sum
```

Copy the hash before the `-` sign.

## 2. Save the hash in a file

```bash
nano hash.txt
```

Paste the hash on its own line, then save:
- Press `Ctrl + O`, then Enter
- Press `Ctrl + X` to exit

## 3. Check whether the wordlist is available

```bash
ls /usr/share/wordlists/
```

If `rockyou.txt.gz` is present but `rockyou.txt` is not, extract it:

```bash
sudo gzip -dk /usr/share/wordlists/rockyou.txt.gz
```

## 4. Crack the hash

```bash
john --format=Raw-MD5 --wordlist=/usr/share/wordlists/rockyou.txt hash.txt
```

## 5. Display the recovered password

```bash
john --show --format=Raw-MD5 hash.txt
```

Expected result: the sample password `hello123` should be shown.

## Result
The sample MD5 password hash was successfully tested with John the Ripper, and the original sample password was recovered.

## Viva
**What is John the Ripper?**  
John the Ripper is a password auditing tool used to test password strength by attempting to recover passwords from password hashes.

**What is a hash?**  
A hash is a fixed-length output produced by a hash function from input data. Password systems store password hashes rather than plain-text passwords.

**Why use a wordlist?**  
A wordlist contains candidate passwords that the tool tries against the hash.

> Use only sample hashes or password hashes you are authorized to audit.
