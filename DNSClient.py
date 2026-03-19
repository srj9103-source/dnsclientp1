import dns.resolver

#Srihan Joginipalli

local_host_ip = '127.0.0.1'
real_name_server = '8.8.8.8'  # Google Public DNS


domainList  = ['example.com.','safebank.com.','google.com.','nyu.edu.','legitsite.com.']

def query_local_dns_server(domain,question_type):
    resolver = dns.resolver.Resolver()
    resolver.nameservers = [local_host_ip]
    answers = resolver.resolve(domain, question_type)  # provide the domain and question_type

    ip_address = answers[0].to_text()
    return ip_address

# Define a function to query a public DNS server for the IP address of a given domain name
def query_dns_server(domain,question_type):
    resolver = dns.resolver.Resolver()
    resolver.nameservers = [real_name_server]
    answers = resolver.resolve(domain, question_type)  # provide the domain and question_type

    ip_address = answers[0].to_text()
    return ip_address

# Define a function to compare the results from the local and public DNS servers for each domain name in the list
def compare_dns_servers(domainList,question_type):
    for domain_name in domainList:
        local_ip_address = query_local_dns_server(domain_name,question_type)
        public_ip_address = query_dns_server(domain_name,question_type)
        if local_ip_address != public_ip_address:
            return False
    return True

# Define a function to print the results from querying both the local and public DNS servers for each domain name in the domainList
def local_external_DNS_output(question_type):
    print("Local DNS Server")
    for domain_name in domainList:
        ip_address = query_local_dns_server(domain_name,question_type)
        print(f"The IP address of {domain_name} is {ip_address}")

    print("\nPublic DNS Server")

    for domain_name in domainList:
        ip_address = query_dns_server(domain_name,question_type)
        print(f"The IP address of {domain_name} is {ip_address}")


def exfiltrate_info(domain,question_type):  # testing method for part 2
    data = query_local_dns_server(domain,question_type)
    return data


if __name__ == '__main__':

    question_type = 'A'


    result = query_dns_server('nyu.edu.', question_type)
    print(result)

