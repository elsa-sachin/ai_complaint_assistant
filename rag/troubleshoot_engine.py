def run_troubleshoot(steps):

    if not steps:
        print("No troubleshooting steps found.")
        return False

    print("\nLet's try some troubleshooting steps.\n")


    attempted_steps = []
    for i, step in enumerate(steps, start=1):

        print(f"Step {i}: {step}")
        
        if i == len(steps):
            print("\nThe issue could not be resolved through troubleshooting.")
            return False,attempted_steps
        
        user_input = input("Did this fix the issue? (yes/no): ")

        attempted_steps.append(step)

        if user_input.lower() == "yes":
            print("Great! Your issue is resolved.")
            return True,attempted_steps
        
    return False,attempted_steps

    
  