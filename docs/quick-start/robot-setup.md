# 2. Robot setup

Your Squarobot arrives with Ubuntu and ROS 2 already installed on its microSD card. You only need to connect it to your Wi-Fi.

!!! warning "Use a 2.4 GHz network"
    The robot connects to 2.4 GHz Wi-Fi. If your router has separate 2.4 and 5 GHz networks, use the 2.4 GHz one.

## Connect the robot to your Wi-Fi

1. Take the microSD card out of the robot and put it in the USB card reader.
2. Plug the reader into a computer running Ubuntu and open the partition named **writable**.
3. Open the network settings file:

    ```bash
    cd /media/$USER/writable/etc/netplan/
    sudo nano 50-cloud-init.yaml
    ```

4. Put your Wi-Fi name and password in the `wifis` section, exactly like this:

    ```yaml
    network:
      version: 2
      wifis:
        wlan0:
          dhcp4: true
          access-points:
            "YOUR_WIFI_NAME":
              password: "YOUR_WIFI_PASSWORD"
    ```

    Keep the double quotes, and indent with spaces, never Tab.

5. Save with ++ctrl+o++ then ++enter++, exit with ++ctrl+x++, and eject the card safely.
6. Put the card back in the robot, switch it on, and wait about 3 minutes.

## Log in to the robot

Your laptop must be on the same Wi-Fi.

```bash
ssh robotry@robotry.local
```

If that name isn't found, find the robot's IP address with [Angry IP Scanner](https://angryip.org) or the Fing app (look for the hostname **robotry** or a Raspberry Pi device), then:

```bash
ssh robotry@<ROBOT_IP>
```

Use the login details sent with your robot. After your first login, change the password:

```bash
passwd
```

!!! tip "REMOTE HOST IDENTIFICATION HAS CHANGED"
    This warning is normal after re-flashing a card. Clear the old key and log in again:
    `ssh-keygen -R robotry.local` (or `ssh-keygen -R <ROBOT_IP>`).

## Set the ROS domain on the robot

```bash
echo "export ROS_DOMAIN_ID=30" >> ~/.bashrc   # same number as on your laptop
source ~/.bashrc
```
