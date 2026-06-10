import socket

HOST = "IP"     # Replace with the correct IP address
PORT = 0        # Replace with the correct port

def min_path_sum(grid):
    rows = len(grid)
    cols = len(grid[0])
    # create a grid full of zeros
    dp = [[0] * cols for _ in range(rows)]
    dp[0][0] = grid[0][0]
    # fill the first row with the sums
    for j in range(1, cols):
        dp[0][j] = dp[0][j - 1] + grid[0][j]
    # fill the first column with the sums
    for i in range(1, rows):
        dp[i][0] = dp[i - 1][0] + grid[i][0]
    # fill the rest of the grid with the minimum sums
    for i in range(1, rows):
        for j in range(1, cols):
            dp[i][j] = min(dp[i - 1][j], dp[i][j - 1]) + grid[i][j]
    # last row, last column
    return dp[rows - 1][cols - 1]

def recv_until_prompt(s):
    """Accumulate data until the '> ' prompt appears."""
    data = ""
    while True:
        # read the first 4096 bytes and decode
        chunk = s.recv(4096).decode()
        if not chunk:
            break
        data += chunk
        if data.endswith("> "):
            break
    return data

def parse_and_solve(data):
    # list of lines
    lines = [l for l in data.strip().split('\n') if l.strip()]
    # list with the numbers of the grid
    flat   = list(map(int, lines[-2].split()))
    raws_cols = list(map(int, lines[-3].split()))
    n_rows = raws_cols[0]
    n_cols = raws_cols[1]
    # create the grid
    grid   = [flat[i * n_cols:(i + 1) * n_cols] for i in range(n_rows)]
    return min_path_sum(grid)

def main():
    s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    s.connect((HOST, PORT))
    s.settimeout(10)

    data = recv_until_prompt(s)
    print(data)

    for i in range(1, 101):
        try:
            # solve the challenge
            answer = parse_and_solve(data)
        except Exception as e:
            print(f"[!] Round {i} parse error: {e}")
            print(f"[!] Raw data:\n{repr(data)}")
            break

        print(f"[{i}/100] Answer: {answer}")
        s.sendall((str(answer) + '\n').encode())

        try:
            # receive the instructions for the next challenge
            data = recv_until_prompt(s)
            print(data)
        except socket.timeout:
            print("[*] No more data — done.")
            break

    s.close()

main()
