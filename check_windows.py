import pygetwindow as gw


print("\n========== OPEN WINDOWS ==========\n")


windows = gw.getAllWindows()


for i, window in enumerate(windows):

    try:

        print(
            f"{i}: "
            f"title='{window.title}' | "
            f"position=({window.left},{window.top}) | "
            f"size={window.width}x{window.height}"
        )

    except Exception:
        pass


print("\n==================================\n")