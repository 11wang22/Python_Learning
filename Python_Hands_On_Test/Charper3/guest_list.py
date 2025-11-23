guest_list = ['XuDanhong','Lizhenyu','Lideyou']
print(f"Initial guest list: {','.join(guest_list)}")

print(f"{guest_list[2]} can't make it to the dinner.")
print("Updating guest list...")
guest_list[2] = 'Wangxiaolong'
print(f"Updated guest list: {','.join(guest_list)}")

print("there's a bigger table, so adding more guests.")
guest_list.insert(0, 'Chenchen')
guest_list.insert(2, 'Lijiahao')
guest_list.append('Zhaoliu')
print(f"New guest list: {','.join(guest_list)}")

print("Due to unforeseen circumstances, can only invite two guests.")
while len(guest_list) > 2:
    removed_guest = guest_list.pop()
    print(f"Sorry {removed_guest}, I can't invite you to dinner.")  
print(f"Remaining guests: {','.join(guest_list)}")
for guest in guest_list:
    print(f"Dear {guest}, you are invited to dinner.")
print("Cleaning up guest list...")
del guest_list[0]
del guest_list[0]
print(f"Final guest list: {guest_list}")
