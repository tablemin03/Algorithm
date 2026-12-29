#include <iostream>
using namespace std;

int arr[260];
int main() {
	ios::sync_with_stdio(0); cin.tie(0);

	int n, m, b, mx = 0, mn = 256, cnt = 0;
	cin >> n >> m >> b;
	for (int i = 0; i < n; i++) {
		for (int j = 0; j < m; j++) {
			int x;
			cin >> x;
			if (x > mx) mx = x;
			else if (x < mn) mn = x;
			arr[x]++;
		}
	}
	while (mn != mx) {
		if (arr[mn] <= b && arr[mn] <= arr[mx] * 2) {
			arr[mn + 1] += arr[mn];
			b -= arr[mn];
			cnt += arr[mn];
			arr[mn] = 0;
			mn++;
		}
		else {
			arr[mx - 1] += arr[mx];
			b += arr[mx];
			cnt += arr[mx] * 2;
			arr[mx] = 0;
			mx--;
		}
	}
	cout << cnt << ' ' << mx;
}