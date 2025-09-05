import boto3
import json

ec2 = boto3.client('ec2', region_name='ap-south-1')  # Change region if needed

def lambda_handler(event, context):
    action = event.get("action")  # Expected: create/start/stop/terminate
    instance_id = event.get("instance_id")  # Needed for start/stop/terminate

    if action == "create":
        response = ec2.run_instances(
            ImageId="ami-0861f4e788f5069dd",  # Replace with your AMI ID
            InstanceType="t3.micro",          # Free tier type
            MinCount=1,
            MaxCount=1,
            SecurityGroupIds=["sg-05b5940749a877803"],  # Replace with SG ID
            SubnetId="subnet-097f421cfc8a05f2d"        # Replace with Subnet ID
        )
        instance_id = response['Instances'][0]['InstanceId']
        return {"message": "Instance created", "instance_id": instance_id}

    elif action == "start" and instance_id:
        ec2.start_instances(InstanceIds=[instance_id])
        return {"message": f"Instance {instance_id} started"}

    elif action == "stop" and instance_id:
        ec2.stop_instances(InstanceIds=[instance_id])
        return {"message": f"Instance {instance_id} stopped"}

    elif action == "terminate" and instance_id:
        ec2.terminate_instances(InstanceIds=[instance_id])
        return {"message": f"Instance {instance_id} terminated"}

    else:
        return {"error": "Invalid action or missing instance_id"}
