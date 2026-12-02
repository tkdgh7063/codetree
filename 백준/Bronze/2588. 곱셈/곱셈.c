int main(){
    int a=0;
    int b=0;
    scanf("%d\n%d", &a, &b);
    printf("%d\n", a*(b%100%10));
    printf("%d\n", a*(b%100/10));
    printf("%d\n", a*(b/100));
    printf("%d", a*b);
}