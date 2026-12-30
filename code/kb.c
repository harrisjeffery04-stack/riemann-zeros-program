#include <stdio.h>
#include "flint/fmpz.h"
#include "flint/acb_dirichlet.h"
int main(void){ const char *n[]={"1000000000001","1000000050001","100000000000001","10000000000000001","1000000000000000001","100000000000000000001","1000000000000000000001","10000000000000000050001"};
 fmpz_t p; fmpz_init(p); for(int i=0;i<8;i++){fmpz_set_str(p,n[i],10); printf("%s %lu\n",n[i],acb_dirichlet_turing_method_bound(p));} return 0;}
