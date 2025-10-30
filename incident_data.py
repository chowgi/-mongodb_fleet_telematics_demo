"""
Incident report data for EROAD fleet telematics demo.
Contains realistic incident descriptions with varied severities, types, and locations.
"""

from datetime import datetime, timedelta
import random

# Vehicle and driver IDs to use
vehicle_ids = [f'vehicle_{i:03d}' for i in range(1, 31)]
driver_ids = [f'driver_{i:03d}' for i in range(1, 21)]

# Incident types and their frequencies
incident_types = {
    'Mechanical Failure': 0.25,
    'Collision': 0.20,
    'Maintenance': 0.25,
    'Safety Event': 0.30
}

# New Zealand locations
locations = [
    'Auckland, Northern Motorway',
    'Wellington CBD',
    'Hamilton, State Highway 1',
    'Christchurch, Central City',
    'Dunedin, Central Business District',
    'Tauranga, Bay of Plenty',
    'Napier, Marina District',
    'Queenstown, Lake Wakatipu Road',
    'Rotorua, Thermal Drive',
    'Palmerston North, Main Street',
    'Invercargill, Southland',
    'Gisborne, Poverty Bay',
    'New Plymouth, Taranaki',
    'Whangarei, Northland',
    'Timaru, Canterbury'
]

# Incident templates with placeholders
incident_templates = [
    {
        'incident_type': 'Mechanical Failure',
        'templates': [
            'Brake system failure detected while descending steep hill. Driver engaged emergency brake and vehicle came to safe stop. No injuries. Towing required.',
            'Complete brake failure at low speed. Driver used parking brake and manual downshifting to stop. Investigation shows brake fluid leak.',
            'Transmission failure during city driving. Vehicle stuck in gear. Driver called roadside assistance. Tow to service center required.',
            'Engine overheating warning light activated. Pulled over immediately. Diagnosed as coolant leak. Repaired on-site by mobile mechanic.',
            'Steering wheel lock mechanism malfunction. Driver able to safely pull vehicle to side of road. Emergency services notified.',
            'Exhaust system failure with visible smoke. Vehicle emitted loud noises. Driver reported to dispatch immediately. Inspection required.',
            'Battery completely drained. Vehicle unable to start after stop. Jump start successful but battery replacement needed.',
            'Alternator failure during highway travel. Dashboard warning lights illuminated. Driver safely exited highway and called for assistance.',
            'Power steering failure while navigating roundabout. Driver used increased physical effort to complete maneuver safely.',
            'Radiator hose burst causing coolant spray. Driver noticed temperature gauge rising. Stopped immediately before engine damage.',
            'Fuel pump failure. Vehicle stalled at intersection. Traffic disruption minimal. Tow truck dispatched.',
            'Clutch mechanism failure. Transmission unable to engage gears. Driver safely pulled over. Mechanic required.',
            'ABS system malfunction detected by diagnostics. Braking performance degraded but functional. Service appointment scheduled.',
            'Turbocharger failure on diesel engine. Loss of power during acceleration. Driver adapted driving style and continued safely.'
        ]
    },
    {
        'incident_type': 'Collision',
        'templates': [
            'Minor rear-end collision during heavy traffic. No injuries. Vehicle sustained cosmetic damage to rear bumper. Police report filed.',
            'Side-impact collision with stationary object in parking lot. Mirror assembly damaged. No other vehicles involved. Driver error.',
            'Low-speed collision with traffic barrier on slip road. Driver misjudged turn radius. Minor damage to front bumper.',
            'Collision with wildlife at dusk. Driver avoided larger animal but struck smaller one. Front grille damaged. No injuries.',
            'Parking lot incident: Reversing collision with lamppost. Tailgate dented. Driver admitted inattention. No other damage.',
            'Vehicle sideswiped during lane change on motorway. Minor paint transfer. Other driver failed to yield. Police report filed.',
            'Curb impact while parking. Wheel rim damaged and tire deflated. Driver changed tire and continued journey.',
            'Chain collision avoided: Driver performed emergency stop. Following vehicle made minor contact with rear bumper.',
            'Low-speed collision with fixed object in construction zone. Temporary signage not noticed. Front headlight assembly cracked.',
            'Vehicle backed into parked car in shopping center. Driver identified and left contact details. Insurance claim initiated.',
            'Collision with debris on roadway. Tire blowout and rim damage resulted. Vehicle pulled safely to breakdown lane.',
            'Side mirror clipped by passing vehicle on narrow street. Mirror housing broken. No other vehicle stopped.',
            'Collision with loading ramp at distribution center. Loading bay design contributed to visibility issue. Safety review recommended.'
        ]
    },
    {
        'incident_type': 'Maintenance',
        'templates': [
            'Flat tire on highway. Driver safely changed tire. Inspection revealed screw puncture. Tire replaced with spare.',
            'Worn brake pads detected during routine inspection. Immediate replacement required. Vehicle taken out of service temporarily.',
            'Engine oil change overdue. Warning light activated. Service completed at authorized dealer within same day.',
            'Windshield wiper motor failure during rain event. Driver used intermittent mode until reaching service station. Replacement installed.',
            'Headlight bulb failure identified during night driving. Driver used high beam as temporary solution. Bulb replaced next morning.',
            'Battery terminal corrosion discovered. Starting issues intermittent. Cleaned terminals and applied protective coating.',
            'Air filter replacement needed. Decreased engine performance noticed. Service completed during planned maintenance window.',
            'Tire pressure monitoring system alert. All tires checked and pressures adjusted. No punctures found.',
            'Loose battery connection causing intermittent electrical issues. Terminals tightened and secured properly.',
            'Exhaust bracket rusted through. Rattling noise from undercarriage. Bracket replaced and exhaust system inspected.',
            'Routine service interval reached. Full service completed including fluids, filters, and inspection of wear components.',
            'Door latch mechanism sticking. Driver reported difficulty closing door securely. Lubrication resolved issue.',
            'Dashboard warning light for low washer fluid. Refilled at next fuel stop. No underlying issues detected.',
            'Vibration noticed at highway speeds. Wheel balancing checked and corrected. Tire rotation also performed.'
        ]
    },
    {
        'incident_type': 'Safety Event',
        'templates': [
            'Driver reported near miss with pedestrian crossing. Vehicle performing evasive maneuver. Review of dash cam footage required.',
            'Harsh braking event followed by report of animal crossing road. Driver safely avoided collision. Wildlife safe.',
            'Driver reported feeling unwell and pulled over safely. Paramedics called as precaution. Driver admitted to hospital for observation.',
            'Near miss reported at intersection. Other driver ran red light. No collision occurred. Incident logged for safety analysis.',
            'Sudden flat tire caused vehicle veer. Driver maintained control and safely stopped. Changed tire and continued.',
            'Debris impact on windshield from passing vehicle. Glass cracked but held. Windshield replacement scheduled.',
            'Road rage incident reported. Other driver displayed aggressive behavior. Driver avoided escalation by changing route.',
            'Poor visibility due to heavy fog. Driver reduced speed significantly and increased following distance. No incidents occurred.',
            'Fall asleep at wheel warning detected by in-cab monitoring system. Driver pulled over for rest break immediately.',
            'Medical emergency during journey. Driver used emergency assistance button. Paramedics dispatched and driver evaluated.',
            'Harsh acceleration and braking pattern detected during urban driving. Review of driver behavior recommended.',
            'Vehicle hydroplaned during heavy rain. Driver regained control and slowed to appropriate speed for conditions.',
            'GPS navigation error led driver onto unsuitable road. Vehicle struggled with terrain. Driver backtracked and rerouted.',
            'Distracted driving behavior indicated by multiple lane departures. In-cab alert activated. Driver regained focus.',
            'Cargo shift detected by load sensors. Driver stopped to secure load. No damage to cargo or vehicle.',
            'Extreme weather conditions: Hail damage to vehicle exterior. Driver sought shelter under overpass.',
            'Police interception during routine traffic stop. Vehicle and driver found in compliance. No issues identified.',
            'Excessive speed detected by GPS monitoring. Driver notified in real-time and reduced speed appropriately.',
            'Report of vehicle instability at high speeds. Balancing and alignment issues identified during service inspection.'
        ]
    }
]

def generate_incidents(count=100):
    """
    Generate a list of incident reports.
    
    Args:
        count: Number of incidents to generate (default: 100)
    
    Returns:
        List of incident dictionaries
    """
    incidents = []
    
    # Calculate distribution based on incident type frequencies
    type_counts = {}
    for incident_type, frequency in incident_types.items():
        type_counts[incident_type] = int(count * frequency)
    
    # Adjust for rounding
    total_assigned = sum(type_counts.values())
    if total_assigned < count:
        type_counts['Safety Event'] += count - total_assigned
    
    # Generate incidents
    incident_id_counter = 1
    for incident_type, template_group in enumerate(incident_templates):
        type_name = template_group['incident_type']
        templates = template_group['templates']
        num_for_type = type_counts.get(type_name, 0)
        
        for _ in range(num_for_type):
            # Select random template
            template = random.choice(templates)
            
            # Determine severity based on incident type
            if type_name == 'Mechanical Failure':
                severity = random.choices(
                    ['High', 'Medium', 'Low'],
                    weights=[50, 40, 10]
                )[0]
            elif type_name == 'Collision':
                severity = random.choices(
                    ['High', 'Medium', 'Low'],
                    weights=[30, 50, 20]
                )[0]
            elif type_name == 'Maintenance':
                severity = random.choices(
                    ['High', 'Medium', 'Low'],
                    weights=[10, 30, 60]
                )[0]
            else:  # Safety Event
                severity = random.choices(
                    ['High', 'Medium', 'Low'],
                    weights=[40, 40, 20]
                )[0]
            
            # Determine status
            status_weights = ['resolved', 'pending', 'investigating', 'resolved']
            status = random.choices(
                status_weights,
                weights=[70, 15, 10, 5]
            )[0]
            
            incident = {
                'incident_id': f'INC-{incident_id_counter:03d}',
                'vehicle_id': random.choice(vehicle_ids),
                'driver_id': random.choice(driver_ids),
                'incident_type': type_name,
                'description': template,
                'severity': severity,
                'timestamp': datetime.now() - timedelta(days=random.randint(1, 90)),
                'location': random.choice(locations),
                'status': status
            }
            
            incidents.append(incident)
            incident_id_counter += 1
    
    # Shuffle to randomize order
    random.shuffle(incidents)
    
    return incidents

