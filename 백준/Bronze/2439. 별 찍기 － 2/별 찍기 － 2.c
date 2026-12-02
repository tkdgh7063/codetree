#include <stdio.h>

int main()
{
    int num = 0;
    int i, j, t;
    scanf("%d", &num);
    for (i = 0; i < num; i++)
    {
        for (j = 0; j < num - i - 1; j++)
        {
            printf(" ");
        }
        for (t = 0; t < i + 1; t++)
        {
            printf("*");
        }
        printf("\n");
    }
    return 0;
}