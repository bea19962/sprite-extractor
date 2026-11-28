# Development Workflow with Procreate

Sprite Extractor can be used remotely from an iPad. Sprite sheets are created in Procreate, transferred to a target PC and processed through SSH. The extracted assets can then be transferred back to the iPad.

## Requirements

### iPad

- Procreate
- An SSH and SFTP client. Termius for example.
- Access to the same local network as the target PC

### Target PC

- Windows or Linux
- Python and [uv](https://docs.astral.sh/uv/)
- Sprite Extractor repository
- OpenSSH Server

## 1. Configure the target PC

### Linux (Ubuntu / Debian)

```bash
sudo apt install openssh-server
sudo systemctl enable --now ssh
ip a
```

### Windows

Run PowerShell as Administrator:
[openssh install](https://learn.microsoft.com/en-us/windows-server/administration/openssh/openssh_install_firstuse?tabs=gui&pivots=windows-10)

```powershell
Add-WindowsCapability -Online -Name OpenSSH.Server~~~~0.0.1.0
Start-Service sshd
Set-Service -Name sshd -StartupType Automatic
ipconfig
```

If the connection fails, check that the firewall allows incoming SSH connections on TCP port 22 on the trusted local network.

## 2. Prepare Sprite Extractor

Open a terminal in your existing Sprite Extractor repository on the target PC:

```bash
uv sync
uv run sprite-extractor --help
```

Create two folders inside the repository for incoming images and generated assets:

```text
sprite-extractor/
├── incoming/
├── extracted/
├── src/
└── pyproject.toml
```

These are suggested workspace folders, not required parts of the application. Create them using your file manager or terminal. Optionally add `incoming/` and `extracted/` to `.gitignore`.

## 3. Create a sprite sheet in Procreate

1. Create a canvas whose dimensions are multiples of the desired tile size. For example, a 128 × 128 px canvas accommodates sixteen 32 × 32 px tiles.
2. Open **Actions > Canvas > Drawing Guide > Edit Drawing Guide**.
3. Select **2D Grid** and set the grid size to the desired tile size (e.g. 32 px).
4. Draw each sprite within its corresponding grid cell. Avoid unintended spacing or margins.
5. Disable the background layer if transparent sprites are required.
6. Open **Actions > Share > PNG**.
7. Select **Save to Files** and save the image as `characters.png`.

## 4. Transfer the sprite sheet using SFTP

Configure a connection in your iPad SSH/SFTP client using the following details:

| Setting | Example |
| --- | --- |
| Host | `192.168.1.100` |
| Port | `22` |
| Username | Your PC username |
| Authentication | SSH key or account password |

Replace the example IP address with the actual address of your target PC. Verify the SSH host key fingerprint when connecting for the first time.

Open the SFTP file browser, navigate to the repository's `incoming/` directory and upload `characters.png` from the iPad Files app.

## 5. Extract the sprites via SSH

Open an SSH terminal on the iPad and navigate to the Sprite Extractor repository. Use its actual path on the target PC.

Linux example:

```bash
cd ~/projects/sprite-extractor
```

Windows PowerShell example:

```powershell
cd 'D:\Python Projects\sprite-extractor'
```

Run Sprite Extractor:

```bash
uv run sprite-extractor incoming/characters.png -w 32 -H 32 -o extracted/characters
```

| Argument | Description |
| --- | --- |
| `incoming/characters.png` | Input sprite sheet |
| `-w 32` | Tile width in pixels |
| `-H 32` | Tile height in pixels |
| `-o extracted/characters` | Output directory |

The extraction runs on the target PC, not on the iPad.

## 6. Retrieve the extracted sprites

Open the SFTP file browser again and navigate to `extracted/characters/`. Transfer the generated files to the iPad Files app. Individual PNG sprites can also be imported into Procreate for further editing.


## Troubleshooting

| Problem | Possible solution |
| --- | --- |
| SSH connection refused | Check that the SSH server is running and the firewall permits the connection. |
| Connection times out | Verify the IP address, network connection and PC sleep state. |
| `uv` is not recognized | Check that uv is installed and available in the remote shell's PATH. |
| Input file not found | Verify the uploaded filename and current working directory. |
| Sprites are misaligned | Check the Procreate canvas dimensions, grid size and extraction tile dimensions. |
| SFTP unavailable | Check whether your iPad client supports file transfers under your current plan. |