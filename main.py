import os
import subprocess
import sys

rule = (
    """KERNEL=="uinput", MODE="0660", TAG+="uaccess", OPTIONS+="static_node=uinput" """
)


def reload():
    subprocess.run(
        ["udevadm", "control", "--reload-rules"],
        check=True,
    )
    subprocess.run(
        ["udevadm", "trigger"],
        check=True,
    )
    print("reloaded!")


def main():
    if os.geteuid() == 0:
        try:
            with open("/etc/udev/rules.d/99-uinput.rules", "x") as f:
                f.write(rule)
                reload()
        except FileExistsError:
            print("File already exists.")
            choice = input("Overwrite? [y/N]: ")
            if choice == "y":
                with open("/etc/udev/rules.d/99-uinput.rules", "w") as f:
                    f.write(rule)
                    reload()
            else:
                print("aborted.")
                sys.exit(1)
        print("done, log out and log back in.")
    else:
        print("run with root.")


if __name__ == "__main__":
    main()
