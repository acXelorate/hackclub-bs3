shop=[
    {
        "type": "unit",
        "index": 10,
        "cost": 1000
    },
    {
        "type": "unit",
        "index": 11,
        "cost": 1500
    },
    {
        "type":"unit",
        "index":12,
        "cost":2000,
        "limit":["campaign",0,10]
    },
    {
        "type":"unit",
        "index":13,
        "cost":2500,
        "limit":["campaign",0,15]
    },
    {
        "type":"unit",
        "index":14,
        "cost":3000,
        "limit":["campaign",0,15]
    },
    {
        "type":"unit",
        "index":16,
        "cost":3000,
        "limit":["campaign",0,20]
    },
    {
        "type":"unit",
        "index":17,
        "cost":3000,
        "limit":["campaign",0,20]
    },
    {
        "type": "upgrade",
        "name": "Efficiency",
        "cost": 1000,
        "cap": 10,
        "scale": 1.2
    }
    
]

slotChoices=[
    [18,19,20],
    [27,29,30]
]

slotRemaining=[]

{
    "type": "currency",
    "name": "slot",
    "index": 0,
    "title": "Classic Token",
    "cost": 2500,
    "limit": ["campaign",0,20],
    "sprite": 0,
    "quantity": 1
}