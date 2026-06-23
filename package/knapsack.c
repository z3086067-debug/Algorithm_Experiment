#include <stdio.h>
#include <stdlib.h>
#include <time.h>

typedef struct {
    int id;
    double weight;
    double value;
} Item;

double dynamic_programming(Item items[], int n, int capacity) {
    double *dp = (double *)calloc(capacity + 1, sizeof(double));
    for (int i = 0; i < n; i++) {
        for (int w = capacity; w >= (int)items[i].weight; w--) {
            if (dp[w - (int)items[i].weight] + items[i].value > dp[w])
                dp[w] = dp[w - (int)items[i].weight] + items[i].value;
        }
    }
    double result = dp[capacity];
    free(dp);
    return result;
}

void run_knapsack_experiment() {
    int item_counts[] = {1000, 2000, 3000, 4000, 5000, 6000, 7000, 8000, 9000, 10000, 20000, 40000, 80000, 160000, 320000};
    int capacities[] = {10000, 100000, 1000000};
    
    for (int c_idx = 0; c_idx < 3; c_idx++) {
        for (int i_idx = 0; i_idx < 15; i_idx++) {
            int n = item_counts[i_idx];
            Item *items = (Item *)malloc(n * sizeof(Item));
            for(int k=0; k<n; k++) {
                items[k].id = k + 1;
                items[k].weight = 1.0 + (double)rand() / (RAND_MAX / 99.0);
                items[k].value = 100.0 + (double)rand() / (RAND_MAX / 900.0);
            }
            
            clock_t start = clock();
            double max_val = dynamic_programming(items, n, capacities[c_idx]);
            clock_t end = clock();
            
            printf("Capacity: %d, Items: %d, Time: %.2fms\n", 
                   capacities[c_idx], n, (double)(end - start) * 1000 / CLOCKS_PER_SEC);
            
            free(items);
        }
    }
}