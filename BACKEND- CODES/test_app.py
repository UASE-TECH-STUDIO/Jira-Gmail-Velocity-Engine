def run_test_suite():
    print("🚀 Starting TDD Test Suite...\n")
    service = JiraService()

   
    print("Test 1: Creating a valid task...")
    task = service.create_task({
        "title": "Fix Gmail Auth Bug",
        "description": "The OAuth token is expiring too early."
    })
    assert task.title == "Fix Gmail Auth Bug"
    print(f"✅ Success: Task '{task.id}' created.\n")

 
    print("Test 2: Checking validation (Empty Title)...")
    fail_task = service.create_task({"title": "", "description": "No title"})
    assert "error" in fail_task
    print("✅ Success: System correctly rejected empty title.\n")

    print("Test 3: Updating status to DONE...")
    updated = service.update_status(task.id, Status.DONE)
    assert updated.status == Status.DONE
    print(f"✅ Success: Task {task.id} is now {updated.status}.\n")

    print("🏆 ALL TESTS PASSED! Your modular service is production-ready.")

if __name__ == "__main__":
    run_test_suite()