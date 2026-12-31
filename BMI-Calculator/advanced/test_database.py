
from advanced.database import (
    initialize_database,
    add_user,
    get_users,
    save_record,
    get_history
)


def test_database():

    print("\n===== DATABASE TESTING =====")

    # 1. Initialize database
    initialize_database()

    # 2. Create fictional demo users
    user1 = add_user("Demo User A")
    user2 = add_user("Demo User B")

    print("Users created/retrieved successfully!")

    # 3. Insert sample records only once
    if not get_history(user1):
        save_record(
            user1, 70, 1.75, 22.86, "Normal"
        )

    if not get_history(user2):
        save_record(
            user2, 80, 1.80, 24.69, "Normal"
        )

    # 4. Display users
    print("\nRegistered Users:")

    for user in get_users():
        print(user)

    # 5. Display separate histories
    print("\nDemo User A History:")
    for record in get_history(user1):
        print(record)

    print("\nDemo User B History:")
    for record in get_history(user2):
        print(record)

    # 6. Verify user separation
    assert all(
        record[1] == 70 for record in get_history(user1)
    )
    assert all(
        record[1] == 80 for record in get_history(user2)
    )

    print("\nAll database tests passed!")


if __name__ == "__main__":
    test_database()
