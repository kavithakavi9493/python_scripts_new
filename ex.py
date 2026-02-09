# Define the dictionary first
aws_regions = {
    "us-east-1": "US East",
    "eu-west-1": "Ireland"
}

# Add a new key-value pair
aws_regions["ap-south-1"] = "Mumbai"
print(aws_regions)

# Update an existing key's value
aws_regions["us-east-1"] = "US East (N. Virginia)"
print(aws_regions)

# Add multiple key-value pairs using .update()
aws_regions.update({
    "ca-central-1": "Canada (Central)",
    "sa-east-1": "São Paulo"
})
print(aws_regions)

