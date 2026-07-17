volatile int ap_triggered = 0;

void bsp_main(void) {
    volatile unsigned int* lapic = (unsigned int*)0xFEE00000;

    lapic[0x300 / 4] = 0x000C4500;
    for(volatile int i = 0; i < 10000; i++);

    lapic[0x300 / 4] = 0x000C4670;

    while(ap_triggered == 0) {
        __asm__ volatile("Pause");
    }

    while (1) {
        __asm__ volatile("hlt");
    }
}

void ap_main(void) {
    ap_triggered = 1;

    while (1) {
        __asm__ volatile("hlt");
    }
}