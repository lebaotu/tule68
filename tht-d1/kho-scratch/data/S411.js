makeLesson("S411", {
  "scripts": [
    [
      0,
      [
        "flag"
      ],
      [
        "go",
        -40,
        -50
      ],
      [
        "loop",
        [
          [
            "either",
            [
              "pressed"
            ],
            [
              [
                "go",
                -40,
                [
                  "my"
                ]
              ]
            ],
            [
              [
                "either",
                [
                  ">",
                  [
                    "height"
                  ],
                  0
                ],
                [
                  [
                    "say",
                    "Ngày"
                  ]
                ],
                [
                  [
                    "say",
                    "Còn đêm"
                  ]
                ]
              ]
            ]
          ]
        ]
      ]
    ],
    [
      1,
      [
        "flag"
      ]
    ],
    [
      2,
      [
        "flag"
      ]
    ],
    [
      0,
      [
        "flag"
      ]
    ]
  ],
  "vars": [],
  "lists": {},
  "hiddenVars": [],
  "bugs": [
    {
      "path": [
        0,
        3,
        1,
        0,
        3,
        0,
        1
      ],
      "kind": "condition",
      "wrong": [
        "<",
        [
          "height"
        ],
        0
      ]
    }
  ],
  "count": 1,
  "tests": {
    "x": -40,
    "y": 40,
    "startX": -40,
    "say": "Ngày",
    "wear": 1
  },
  "hint": "Dưới mốc:Đổi vượt chân trời thành còn ở dưới.",
  "positions": [
    [
      -40,
      -50
    ],
    [
      60,
      -10
    ],
    [
      0,
      0
    ]
  ],
  "upright": true,
  "sizes": [
    36,
    36,
    70
  ],
  "layers": [
    3,
    2,
    1
  ],
  "round": {
    "mode": "gesture",
    "target": 0,
    "taps": 1,
    "guide": "Giữ mặt trời kéo dọc. Thả ở y 40, trên chân trời, thì mặt trời nói ngày. Thả ở y -20 thì còn đêm. Mức 1 hết khối nên mầm không nói hộ và không đổi trang phục.",
    "call": "Hiện khoảnh khắc bắt đầu ngày",
    "alt": 4,
    "gestures": [
      {
        "kind": "drag",
        "path": [
          [
            -40,
            -50
          ],
          [
            -40,
            10
          ],
          [
            -40,
            40
          ]
        ],
        "expect": {
          "x": -40,
          "y": 40,
          "startX": -40,
          "wear": 1,
          "say": "Ngày"
        }
      },
      {
        "kind": "drag",
        "path": [
          [
            -40,
            -50
          ],
          [
            -40,
            -30
          ],
          [
            -40,
            -20
          ]
        ],
        "expect": {
          "x": -40,
          "y": -20,
          "startX": -40,
          "wear": 1,
          "say": "Còn đêm"
        }
      }
    ]
  }
});
