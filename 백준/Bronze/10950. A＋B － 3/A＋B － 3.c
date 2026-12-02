#include <stdio.h>
int main(){
    int T=0;
    int a=0;
    int b=0;
    scanf("%d", &T);
    for(int i=0;i<T;i++){
        scanf("%d %d", &a, &b);
        printf("%d\n", a+b);
    }
    return 0;
}