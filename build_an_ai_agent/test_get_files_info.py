from functions.get_files_info import get_files_info


def print_format(dir: str) -> None:
    result = get_files_info("calculator", dir)

    print(f"Result for {'current' if dir == '.' else f"'{dir}'"} directory:")
    if "Error" in result:
        print(f"    {result}")
        return

    print(result)


print_format(".")
print_format("pkg")
print_format("/bin")
print_format("../")
