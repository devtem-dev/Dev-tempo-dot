#include <iostream>
#include <string>

using namespace std;

int main() {
    string n; 
    int a;
    cout << "Enter Your Name: ";
    cin >> n;
    cout << "Hello " << n << " please enter your age: "; 
    cin >> a;
    a = a+1;
    cout << n << ", next year you will be " << a << " years old." << "\n";
    return 0;
}
