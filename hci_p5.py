def klm_analysis(device, p_time):
    H = 0.4  # Hand on mouse
    B = 0.1  # Double clicked on button
    M = 1.2  # Think
    # p_time    # point on icon

    # Method 1: Double click on desktop icon (H + M + P + B*2)
    method1 = H + M + p_time + B * 2

    # Method 2: Start menu click on desktop icon (H + M + P + B + M + P + B)
    method2 = H + M + p_time + B + M + p_time + B
    
    print(f"{device} KLM Analysis")
    print(f"Method 1 (Desktop Double-Click): {method1:.2f} sec")
    print(f"Method 2 (Start Menu Open): {method2:.2f} sec")

klm_analysis("Mouse",1.1)
klm_analysis("Trackball",1.5)
