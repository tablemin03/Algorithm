#include <iostream>
#include <vector>
using namespace std;

vector<long> dis(100000);
vector<long> price(100001);
int main() {
	ios::sync_with_stdio(false);
	cin.tie(NULL);

	long n, total = 0;
	cin >> n;
	for (int i = 0; i < n-1; i++) {
		cin >> dis[i];
	}
	for (int i = 0; i < n; i++) {
		cin >> price[i];
	}
	total = dis[0] * price[0];
	long min = price[0];
	for (int i = 1; i < n - 1; i++) {
		if (price[i] < min) {
			min = price[i];
		}
		total += min * dis[i];
	}
	cout << total;
}