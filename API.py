import ipaddress
import routeros_api

# IP Range
network = ipaddress.ip_network('192.168.0.1')

# Login credentials
username = 'admin'
password = 'pass'
port = 56988  # API Port

# Service configurations
new_ssh_port = '1478'
new_winbox_port = '2080'
new_port_api = '1479'
allowed_ips = '185.129.200.170,185.129.200.171'

# Users to be checked
user_to_disable_or_remove = 'user remove or disable'
new_user_name = 'user new'
new_user_password = 'pass new'
new_user_group = 'full'

for ip in network.hosts():
    print(f"\nTrying to connect to {ip}:{port}")
    try:
        # Connect to router
        connection = routeros_api.RouterOsApiPool(
            host=str(ip),
            username=username,
            password=password,
            port=port,
            plaintext_login=True
        )
        api = connection.get_api()

        # Disable insecure services
        service_api = api.get_resource('/ip/service')
        service_api.set(id='www-ssl', disabled='true')
        service_api.set(id='www', disabled='true')
        service_api.set(id='ftp', disabled='true')
        service_api.set(id='api-ssl', disabled='true')
        service_api.set(id='telnet', disabled='true')

        # Change ports and restrict access
        service_api.set(id='winbox', port=new_winbox_port, address=allowed_ips)
        service_api.set(id='ssh', port=new_ssh_port, address=allowed_ips)
        service_api.set(id='api', port=new_port_api, address=allowed_ips)

        # Change log memory to 1000 lines - DO NOT TOUCH
        logging_action_api = api.get_resource('/system/logging/action')
        logging_action_api.set(id='memory', memory_lines='1000')

        # User management - DO NOT TOUCH
        user_api = api.get_resource('/user')
        users = user_api.get()
        found_123 = False
        found_852369 = False

        for user in users:
            if user['name'] == user_to_disable_or_remove:
                # ✅ To disable:
                # Remove the # from the line below to disable
                #user_api.set(id=user['id'], disabled='true')
                #print(f"🛑 User '{user_to_disable_or_remove}' disabled on {ip}.")

                # ❌ To remove, replace with this line:
                 user_api.remove(id=user['id'])
                 print(f"❌ User '{user_to_disable_or_remove}' removed from {ip}.")
                 found_123 = True

            if user['name'] == new_user_name:
                found_852369 = True

        if not found_852369:
            user_api.add(
                name=new_user_name,
                password=new_user_password,
                group=new_user_group,
                disabled='false'
            )
            print(f"🧑‍💻 User '{new_user_name}' created on {ip}.")

        print(f"✅ Settings applied to {ip}.")
        connection.disconnect()

    except Exception as e:
        print(f"❌ Error connecting to {ip}:{port} → Probably wrong port or username/password.\nError details: {e}")
print("\nAll routers checked.")
print("Script written by Ziba. 🌹")
print("Do you like me?😊")
# If you touch this code above, the script won't work 🤣 you know what I mean